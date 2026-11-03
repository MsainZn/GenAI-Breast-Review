"""Read-only maturity analysis helpers for the complete quality-passing pool."""
import numpy as np, math, collections
SUB=['ID','TPA','MDT','SDM','SAS','MAR','AXL','REC','POC','COM','FUP']
PHASE={s:('Preoperative'if i<4 else'Operative'if i<8 else'Postoperative')for i,s in enumerate(SUB)}
IND=['patient_facing','patient_endpoint','personalized','source_controlled','extraction','faithfulness_audited','open_generation','public_data','specialized','benchmarking','external_validation','workflow_proximity','integrated_pipeline','deployed','real_clinical','human_eval','prospective']
WEIGHTS={
 'Patient-centeredness':[('patient_facing',.45),('patient_endpoint',.30),('personalized',.25)],
 'Grounding & faithfulness':[('source_controlled',.35),('extraction',.25),('faithfulness_audited',.20),('closed_generation',.20)],
 'Data availability':[('public_data',.65),('public_dataset_count_norm',.35)],
 'Technical maturity':[('evidence_volume_norm',.20),('specialized',.30),('benchmarking',.25),('external_validation',.25)],
 'Workflow integration':[('workflow_proximity',.55),('integrated_pipeline',.25),('deployed',.20)],
 'Clinical validation':[('real_clinical',.25),('external_validation',.20),('human_eval',.20),('prospective',.15),('sample_size_norm',.20)]}
DIMS=list(WEIGHTS)
FIELDS=IND+['closed_generation','sample_size_norm','evidence_volume_norm','public_dataset_count_norm']
FIDX={x:i for i,x in enumerate(FIELDS)}
AX=[('Data availability','Technical maturity'),('Technical maturity','Clinical validation'),('Grounding & faithfulness','Workflow integration'),('Patient-centeredness','Data availability')]

def ranks(x):
    x=np.asarray(x,float)
    result=1+(x[...,None,:]<x[...,:,None]).sum(axis=-1)+.5*((x[...,None,:]==x[...,:,None]).sum(axis=-1)-1)
    return np.where(np.isnan(x),np.nan,result)

def rho(x,y):
    a=ranks(x);b=ranks(y);a=a-a.mean(axis=-1,keepdims=True);b=b-b.mean(axis=-1,keepdims=True)
    den=np.sqrt((a*a).sum(axis=-1)*(b*b).sum(axis=-1))
    return np.divide((a*b).sum(axis=-1),den,out=np.full_like(den,np.nan,dtype=float),where=den>0)

def matrices(rows,upper_missing=False):
    X=[];G=np.zeros((len(rows),len(SUB)))
    assets=sorted({v for r in rows for v in r.get('public_datasets',[])})
    ai={a:i for i,a in enumerate(assets)}
    R=[np.zeros((len(rows),len(assets)),dtype=float)for s in SUB]
    for j,r in enumerate(rows):
        subs=list(dict.fromkeys(s for s in[r['primary_subdomain'],r.get('secondary_subdomain','')]if s))
        assert subs and all(s in SUB for s in subs),(r['source_record_id'],subs)
        n=r.get('sample_size');size=min(1,math.log10(max(1,float(n)))/4)if n is not None and str(n).strip()else float(upper_missing)
        X.append([int(r[i])for i in IND]+[1-int(r['open_generation']),size,0.,0.])
        for s in subs:
            k=SUB.index(s);G[j,k]=1/len(subs)
            for a in r.get('public_datasets',[]):R[k][j,ai[a]]=1
    return np.asarray(X,float),G,R,assets

def features(weights,X,G,R):
    w=np.atleast_2d(weights);total=w@G
    raw=np.einsum('bn,ns,nf->bsf',w,G,X,optimize=True)
    F=np.divide(raw,total[:,:,None],out=np.full_like(raw,np.nan),where=total[:,:,None]>0)
    F[:,:,FIDX['evidence_volume_norm']]=np.log1p(total)/np.log1p(total.max(axis=1))[:,None]
    counts=np.stack([(w@rs>0).sum(axis=1)for rs in R],axis=1)
    F[:,:,FIDX['public_dataset_count_norm']]=counts/np.maximum(1,counts.max(axis=1))[:,None]
    return F,total,counts

def score(F,specification='original'):
    weights={d:list(v)for d,v in WEIGHTS.items()}
    if specification in['indicator_only','indicator_only_uncoupled']:
        derived={'public_dataset_count_norm','evidence_volume_norm','sample_size_norm'}
        weights={d:[(k,w)for k,w in v if k not in derived]for d,v in weights.items()}
    if specification in['uncoupled','indicator_only_uncoupled']:
        weights['Technical maturity']=[(k,w)for k,w in weights['Technical maturity']if k!='external_validation']
    W=np.zeros((len(FIELDS),len(DIMS)))
    for j,d in enumerate(DIMS):
        denom=sum(v for k,v in weights[d])
        for k,v in weights[d]:W[FIDX[k],j]=v/denom
    return 1+4*F@W

def correlations(scores):
    a=np.atleast_3d(scores)if np.asarray(scores).ndim==2 else np.asarray(scores)
    if np.asarray(scores).ndim==2:a=np.asarray(scores)[None,:,:]
    return np.stack([rho(a[:,:,DIMS.index(x)],a[:,:,DIMS.index(y)])for x,y in AX],axis=1)

def bootstrap(rows,n=2000,seed=2026110201,family_weighted=False):
    X,G,R,assets=matrices(rows);rng=np.random.default_rng(seed)
    if family_weighted:
        groups=sorted({r.get('overlap_family_id',r['source_record_id'])for r in rows});gi={g:i for i,g in enumerate(groups)}
        size=collections.Counter(r.get('overlap_family_id',r['source_record_id'])for r in rows)
        ids=np.array([gi[r.get('overlap_family_id',r['source_record_id'])]for r in rows])
        den=np.array([size[r.get('overlap_family_id',r['source_record_id'])]for r in rows],float)
        point=1/den;draws=rng.multinomial(len(groups),np.full(len(groups),1/len(groups)),size=n)[:,ids]/den
    else:
        point=np.ones(len(rows));draws=rng.multinomial(len(rows),np.full(len(rows),1/len(rows)),size=n)
    F,total,count=features(point,X,G,R);B,bt,bc=features(draws,X,G,R)
    return F[0],B,total[0],count[0],assets,point,bt

from pathlib import Path
import json,csv,collections,sys,hashlib,copy,math
import numpy as np

def write_csv(path,rows,fields=None):
    fields=fields or list(rows[0])
    with path.open('w',newline='',encoding='utf-8')as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)

def quant(x):
    x=np.asarray(x);finite=x[np.isfinite(x)]
    return (*[float(v)for v in np.percentile(finite,[2.5,97.5])],len(finite))if len(finite)else(None,None,0)

def main(rows,out,nboot=2000):
    out.mkdir(parents=True,exist_ok=True)
    cohorts={
     'Included 209':[r for r in rows if r['selection_status']=='included'],
     'Full pool 426':rows,
     'Included: generative only':[r for r in rows if r['selection_status']=='included'and r['scope_category']=='G'],
     'Full pool: generative only':[r for r in rows if r['scope_category']=='G'],
     'Included: generative plus masks':[r for r in rows if r['selection_status']=='included'and r['scope_category']in['G','M']],
     'Full pool: generative plus masks':[r for r in rows if r['scope_category']in['G','M']],
     'Full pool: overlap-family weighted':rows,
    }
    specs=['original','indicator_only','uncoupled','indicator_only_uncoupled']
    cohort_rows=[];indicator_rows=[];method_rows=[];score_rows=[];correlation_rows=[];rank_rows=[];point={}
    X0,G0,R0,_=matrices(cohorts['Included 209']);F0,_,_=features(np.ones(209),X0,G0,R0)
    ref={sp:score(F0,sp)[0]for sp in specs}
    for ci,(name,rs)in enumerate(cohorts.items()):
        fw='overlap-family weighted'in name
        F,B,total,breadth,assets,point_weights,bt=bootstrap(rs,n=nboot,seed=2026110201+ci,family_weighted=fw)
        Bfixed=B.copy()
        Bfixed[:,:,FIDX['public_dataset_count_norm']]=F[:,FIDX['public_dataset_count_norm']]
        nr=len(rs);effective=float(point_weights.sum())
        for phase in['Preoperative','Operative','Postoperative']:
            number=sum(w for r,w in zip(rs,point_weights)if r['phase']==phase)
            cohort_rows.append({'cohort':name,'measure':'Phase: '+phase,'count':float(number),'denominator':effective,'proportion':float(number/effective),'record_count':nr})
        for i in IND+['joint_clinical_modalities']:
            number=sum(w*int(r[i])for r,w in zip(rs,point_weights))
            entry={'cohort':name,'indicator':i,'count':float(number),'denominator':effective,'proportion':float(number/effective),'record_count':nr}
            indicator_rows.append(entry)
        for field in['algorithm','training','scope_category']:
            cats=sorted({r[field]for r in rs})
            for cat in cats:
                value=sum(w for r,w in zip(rs,point_weights)if r[field]==cat)
                method_rows.append({'cohort':name,'characteristic':field,'category':cat,'count':float(value),'denominator':effective,'proportion':float(value/effective)})
        for cat in sorted({x for r in rs for x in r['modalities']}):
            value=sum(w for r,w in zip(rs,point_weights)if cat in r['modalities'])
            method_rows.append({'cohort':name,'characteristic':'Clinical data modalities (nonexclusive)','category':cat,'count':float(value),'denominator':effective,'proportion':float(value/effective)})
        point[name]={'record_count':nr,'effective_weight':effective,'public_resources':len(assets),'established_denominators':sum(r.get('sample_size')is not None for r in rs),'scores':{}}
        for sp in specs:
            S=score(F[None,:,:],sp)[0];BS=score(B,sp);BSfixed=score(Bfixed,sp);a=correlations(S)[0];ba=correlations(BS);bafixed=correlations(BSfixed)
            point[name]['scores'][sp]=S.tolist()
            for j,(dx,dy)in enumerate(AX):
                lo,hi,valid=quant(ba[:,j]);baseline=float(correlations(ref[sp])[0,j])
                flo,fhi,fvalid=quant(bafixed[:,j])
                correlation_rows.append({'cohort':name,'specification':sp,'dimension_1':dx,'dimension_2':dy,'rho':float(a[j]),'ci_low':lo,'ci_high':hi,'ci_low_fixed_inventory':flo,'ci_high_fixed_inventory':fhi,'valid_bootstrap_resamples':valid,'bootstrap_resamples':nboot,'baseline_rho':baseline,'change_from_baseline':float(a[j]-baseline)})
            for j,d in enumerate(DIMS):
                rank=float(rho(ref[sp][:,j],S[:,j]));br=rho(ref[sp][:,j],BS[:,:,j]);lo,hi,valid=quant(br)
                flo,fhi,fvalid=quant(rho(ref[sp][:,j],BSfixed[:,:,j]))
                leader=SUB[int(np.argmax(S[:,j]))];baseleader=SUB[int(np.argmax(ref[sp][:,j]))]
                ordered=np.argsort(-S[:,j],kind='stable')
                rank_rows.append({'cohort':name,'specification':sp,'dimension':d,'rank_rho':rank,'ci_low':lo,'ci_high':hi,'ci_low_fixed_inventory':flo,'ci_high_fixed_inventory':fhi,'baseline_leader':baseleader,'leader':leader,'leader_changed':int(leader!=baseleader),'leader_score':float(S[ordered[0],j]),'runner_up':SUB[int(ordered[1])],'runner_up_score':float(S[ordered[1],j]),'leader_gap':float(S[ordered[0],j]-S[ordered[1],j]),'maximum_score_change':float(np.max(np.abs(S[:,j]-ref[sp][:,j]))),'order':';'.join(SUB[int(i)]for i in ordered),'valid_bootstrap_resamples':valid})
                for k,s in enumerate(SUB):
                    low,high,n=quant(BS[:,k,j])
                    flo,fhi,fvalid=quant(BSfixed[:,k,j])
                    score_rows.append({'cohort':name,'specification':sp,'subdomain':s,'phase':PHASE[s],'dimension':d,'score':float(S[k,j]),'ci_low':low,'ci_high':high,'ci_low_fixed_inventory':flo,'ci_high_fixed_inventory':fhi,'primary_records':sum(r['primary_subdomain']==s for r in rs),'contributing_records':sum(s in[r['primary_subdomain'],r['secondary_subdomain']]for r in rs),'fractional_evidence_weight':float(total[k]),'public_resource_count':int(breadth[k]),'valid_bootstrap_resamples':n})
        print(name,'n',nr,'effective',effective,'primaryrhos',np.round(correlations(np.asarray(point[name]['scores']['original'])),3)[0],flush=True)
    for fn,data in[('complete_pool_coverage.csv',cohort_rows),('complete_pool_indicator_comparison.csv',indicator_rows),('complete_pool_method_comparison.csv',method_rows),('complete_pool_maturity_scores.csv',score_rows),('complete_pool_correlations.csv',correlation_rows),('complete_pool_rank_stability.csv',rank_rows)]:write_csv(out/fn,data)
    result={'cohorts':point,'coverage':cohort_rows,'indicators':indicator_rows,'methods':method_rows,'scores':score_rows,'correlations':correlation_rows,'rank_stability':rank_rows,'bootstrap_seed':2026110201,'bootstrap_resamples':nboot}
    (out/'complete_pool_analysis_results.json').write_text(json.dumps(result,indent=2,allow_nan=False))
    return result



if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python complete_pool_sensitivity.py /path/to/separate-output-directory')
    source_dir = Path(__file__).resolve().parent
    output_dir = Path(sys.argv[1]).resolve()
    if output_dir == source_dir:
        raise SystemExit('Use a separate output directory to protect the reviewed files.')
    records = list(csv.DictReader((source_dir / 'complete_study_map.csv').open(encoding='utf-8')))
    for r in records:
        for field in IND + ['joint_clinical_modalities']:
            r[field] = int(r[field])
        r['sample_size'] = float(r['sample_size']) if r['sample_size'].strip() else None
        for field in ['modalities', 'public_datasets', 'sources']:
            r[field] = [x.strip() for x in r[field].split(';') if x.strip()]
    assert len(records) == 426 and len({r['source_record_id'] for r in records}) == 426
    main(records, output_dir)
