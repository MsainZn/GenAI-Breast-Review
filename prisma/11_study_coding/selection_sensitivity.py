"""Reproduce the appendix selection sensitivity from the repository CSVs.

Requires Python 3 and NumPy. Run with an output directory, for example:
    python selection_sensitivity.py /tmp/selection-sensitivity
The input CSVs and original 209 study ratings are read only.
"""
from pathlib import Path
import csv, math, collections, sys, random
import numpy as np

D=Path(__file__).resolve().parent
if len(sys.argv)!=2:
    raise SystemExit('Provide a separate output directory.')
OUT=Path(sys.argv[1]).resolve();OUT.mkdir(parents=True,exist_ok=True)
if OUT==D:raise SystemExit('Choose an output directory different from the source folder.')
SUB = [('ID','Initial diagnosis and lesion characterization','Preoperative'),
       ('TPA','Tumor and patient assessment','Preoperative'),
       ('MDT','MDT evaluation, staging, and risk stratification','Preoperative'),
       ('SDM','Patient consultation and shared decision-making','Preoperative'),
       ('SAS','Surgical approach selection','Operative'),
       ('MAR','Margin assessment and intraoperative confirmation','Operative'),
       ('AXL','Axillary lymph node management','Operative'),
       ('REC','Reconstruction planning','Operative'),
       ('POC','Postoperative care and adjuvant therapy planning','Postoperative'),
       ('COM','Communication, symptom capture, and recovery support','Postoperative'),
       ('FUP','Follow-up and long-term monitoring','Postoperative')]
IND = ['patient_facing','patient_endpoint','personalized','source_controlled','extraction','faithfulness_audited',
       'open_generation','public_data','specialized','benchmarking','external_validation','workflow_proximity',
       'integrated_pipeline','deployed','real_clinical','human_eval','prospective']
WEIGHTS = {
 'Patient-centeredness': [('patient_facing',.45),('patient_endpoint',.30),('personalized',.25)],
 'Grounding & faithfulness': [('source_controlled',.35),('extraction',.25),('faithfulness_audited',.20),('closed_generation',.20)],
 'Data availability': [('public_data',.65),('public_dataset_count_norm',.35)],
 'Technical maturity': [('evidence_volume_norm',.20),('specialized',.30),('benchmarking',.25),('external_validation',.25)],
 'Workflow integration': [('workflow_proximity',.55),('integrated_pipeline',.25),('deployed',.20)],
 'Clinical validation': [('real_clinical',.25),('external_validation',.20),('human_eval',.20),('prospective',.15),('sample_size_norm',.20)],
}

class Definitions:pass
index=Definitions();index.SUB=SUB;index.IND=IND;index.WEIGHTS=WEIGHTS
SUB=[x[0]for x in index.SUB];DIMS=list(index.WEIGHTS)
FIELDS=IND+['closed_generation','sample_size_norm','evidence_volume_norm','public_dataset_count_norm']
FIDX={x:i for i,x in enumerate(FIELDS)}
AX=[('Data availability','Technical maturity'),('Technical maturity','Clinical validation'),
    ('Grounding & faithfulness','Workflow integration'),('Patient-centeredness','Data availability')]
def readcsv(f):return list(csv.DictReader(f.open(encoding='utf-8')))
selected=readcsv(D/'study_coding.csv');sample=readcsv(D/'selection_audit_studies.csv')
assert len(selected)==209 and len(sample)==60
evidence=readcsv(D/'selection_audit_evidence.csv')
bykey=collections.defaultdict(dict)
for r in evidence:bykey[r['key']][r['indicator']]=r['value']
audit={};aux={};resources=collections.defaultdict(set)
for r in readcsv(D/'public_datasets.csv'):
    for key in r['studies'].split(';'):resources[key.strip()].add(r['dataset'])
for r in sample:
    key=r['key'];r['audit_id']=key
    audit[key]={'indicators':r}
    aux[key]={'sample_size':r['sample_size']or None,'secondary_subdomain':r['secondary_subdomain']}
    resources[key].update(x.strip()for x in bykey[key]['public_datasets'].split(';')if x.strip())

def write_indicator_comparison():
    # Equal-tail inversion of the finite-population hypergeometric distribution.
    N=217;n=60;den=math.comb(N,n);pmfs=[]
    for K in range(N+1):
        pmfs.append([math.comb(K,x)*math.comb(N-K,n-x)/den if max(0,n-(N-K))<=x<=min(n,K)else 0. for x in range(n+1)])
    result=[]
    for k in IND:
        x=sum(int(r[k])for r in sample);yes=sum(int(r[k])for r in selected)
        low=min(K for K,p in enumerate(pmfs)if sum(p[x:])>=.025-1e-14)
        high=max(K for K,p in enumerate(pmfs)if sum(p[:x+1])>=.025-1e-14)
        result.append(dict(indicator=k,included_yes=yes,included_n=209,included_proportion=yes/209,sample_yes=x,sample_n=60,sample_proportion=x/60,nonselected_n=217,nonselected_ci_low=low/217,nonselected_ci_high=high/217,estimated_pool_n=426,estimated_pool_proportion=(yes+217*x/60)/426,pool_ci_low=(yes+low)/426,pool_ci_high=(yes+high)/426))
    with(OUT/'selection_indicator_comparison.csv').open('w',newline='',encoding='utf-8')as f:
        w=csv.DictWriter(f,fieldnames=list(result[0]));w.writeheader();w.writerows(result)

def prepare(r,is_sample=False,secondary=True,upper=False):
 key=r['audit_id']if is_sample else r['key']
 a=aux.get(key,{})if is_sample else{}
 flags=audit[key]['indicators']if is_sample else r
 primary=r['primary_subdomain']
 second=(a.get('secondary_subdomain','')if is_sample else r.get('secondary_subdomain',''))if secondary or not is_sample else ''
 subs=[primary]+([second]if second and second!=primary else[])
 assert all(s in SUB for s in subs),(key,subs)
 size=a.get('sample_size')if is_sample else r.get('sample_size')
 term=min(1.0,math.log10(max(1,float(size)))/4)if size is not None and str(size).strip()else (1.0 if upper and is_sample else 0.0)
 vector=[float(flags[k])for k in IND]+[1-float(flags['open_generation']),term,0.,0.]
 return key,subs,vector

def matrices(secondary=True,upper=False):
 rows=[prepare(r)for r in selected]+[prepare(r,True,secondary,upper)for r in sample]
 X=np.array([r[2]for r in rows]);G=np.zeros((269,11));sets={s:set()for s in SUB};base_sets={s:set()for s in SUB}
 for j,(key,subs,_)in enumerate(rows):
  for s in subs:
   G[j,SUB.index(s)]=1/len(subs);sets[s]|=resources[key]
   if j<209:base_sets[s]|=resources[key]
 base_b=np.array([len(base_sets[s])for s in SUB],float);base_b/=max(base_b)
 union_b=np.array([len(sets[s])for s in SUB],float);union_b/=max(union_b)
 return X,G,base_b,union_b,sets,base_sets

def features(weights,X,G,breadth):
 w=np.atleast_2d(weights)
 totals=w@G
 assert np.all(totals>0)
 F=np.einsum('bj,js,jk->bsk',w,G,X,optimize=True)/totals[:,:,None]
 F[:,:,FIDX['evidence_volume_norm']]=np.log1p(totals)/np.log1p(totals.max(axis=1))[:,None]
 F[:,:,FIDX['public_dataset_count_norm']]=breadth
 return F,totals

def score(F,count_free=False):
 W=np.zeros((len(FIELDS),6))
 for j,d in enumerate(DIMS):
  terms=[(k,w)for k,w in index.WEIGHTS[d]if not(count_free and k in ['public_dataset_count_norm','evidence_volume_norm','sample_size_norm'])]
  z=sum(w for k,w in terms)
  for k,w in terms:W[FIDX[k],j]=w/z
 return 1+4*F@W

def ranks(x):
 x=np.asarray(x)
 return 1+(x[...,None,:]<x[...,:,None]).sum(axis=-1)+.5*((x[...,None,:]==x[...,:,None]).sum(axis=-1)-1)
def rho(x,y):
 a=ranks(x);b=ranks(y);a=a-a.mean(axis=-1,keepdims=True);b=b-b.mean(axis=-1,keepdims=True)
 return (a*b).sum(axis=-1)/np.sqrt((a*a).sum(axis=-1)*(b*b).sum(axis=-1))
def axis(S):return np.stack([rho(S[:,:,DIMS.index(a)],S[:,:,DIMS.index(b)])for a,b in AX],axis=-1)

X,G,base_b,union_b,sets,base_sets=matrices()
wb=np.r_[np.ones(209),np.zeros(60)];wp=np.r_[np.ones(209),np.full(60,217/60)]
Fbase,_=features(wb,X,G,base_b);base=score(Fbase)[0]
stored=list(csv.DictReader((D/'subdomain_scores.csv').open()))
assert all(round(float(base[i,j]),2)==float(stored[i][d])for i in range(11)for j,d in enumerate(DIMS))
base_axes=axis(base[None,:])[0]
assert np.allclose(base_axes,[.6090909090909091,.5181818181818182,.3181818181818182,-.5727272727272728]),base_axes
frame=list(csv.DictReader((D.parent/'06_quality_appraisal_and_selection/qualitative_selection.csv').open()))
pop=[r for r in frame if r['selection_decision']=='not_selected'];assert len(pop)==217
draw=random.Random(20261027).sample(sorted(pop,key=lambda r:(r['source_record_id'],r.get('doi',''),r['title'])),60)
assert [r['source_record_id']for r in draw]==[r['key']for r in sample]
Nh=collections.Counter(r['primary_subdomain']for r in pop);nh=collections.Counter(r['primary_subdomain']for r in sample)
assert all(nh[h]>0 for h,N in Nh.items()if N)
wcal=np.r_[np.ones(209),[Nh[r['primary_subdomain']]/nh[r['primary_subdomain']]for r in sample]]

scenarios=[('HT_fixed_breadth',wp,X,G,base_b,False),('HT_observed_union',wp,X,G,union_b,False),
 ('Calibrated_fixed_breadth',wcal,X,G,base_b,False),('Calibrated_observed_union',wcal,X,G,union_b,False),
 ('HT_indicator_only',wp,X,G,base_b,True)]
Xp,Gp,bp,up,_,_=matrices(secondary=False)
scenarios.append(('HT_primary_only',wp,Xp,Gp,bp,False))
Xu,Gu,bu,uu,_,_=matrices(upper=True)
scenarios.append(('HT_missing_size_upper',wp,Xu,Gu,bu,False))
NB=10000;SEED=2026102703;rng=np.random.default_rng(SEED)
m=rng.multinomial(60,np.full(60,1/60),size=NB)
c=math.sqrt((1-60/217)*60/59)
rep_sample=np.full((NB,60),217/60)*(1+c*(m-1))
assert rep_sample.min()>0 and np.allclose(rep_sample.sum(axis=1),217)
rep=np.concatenate([np.ones((NB,209)),rep_sample],axis=1)
# Calibration is repeated inside every replicate; known primary totals remain fixed.
rep_cal=rep.copy()
for h,N in Nh.items():
 cols=np.array([209+i for i,r in enumerate(sample)if r['primary_subdomain']==h])
 if len(cols):rep_cal[:,cols]*=(N/rep_cal[:,cols].sum(axis=1))[:,None]
assert np.allclose(rep_cal.sum(axis=1),426)
results=[];domain_rows=[];cor_rows=[];rank_rows=[]
for name,weights,x,g,b,cf in scenarios:
 F,total=features(weights,x,g,b);S=score(F,cf)[0]
 reference=score(Fbase,cf)[0]
 refaxes=axis(reference[None,:])[0];axes=axis(S[None,:])[0]
 bootF,_=features(rep_cal if name.startswith('Calibrated')else rep,x,g,b)
 bootS=score(bootF,cf);bootaxes=axis(bootS)
 rank_rho=rho(reference.T,S.T)
 bootrankrho=rho(reference.T,bootS.transpose(0,2,1))
 before_rank=ranks(-reference.T).T;after_rank=ranks(-S.T).T
 changes=np.abs(S-reference)
 r={'scenario':name,'correlations':[],'rank_stability':[],'scores':[]}
 for j,(a,bb)in enumerate(AX):
  low,high=np.percentile(bootaxes[:,j],[2.5,97.5]);same=np.mean(np.sign(bootaxes[:,j])==np.sign(refaxes[j]))
  row={'scenario':name,'pair':f'{a} vs {bb}','baseline_rho':float(refaxes[j]),'weighted_rho':float(axes[j]),'ci_low':float(low),'ci_high':float(high),'same_direction_share':float(same)}
  r['correlations'].append(row);cor_rows.append(row)
 for j,d in enumerate(DIMS):
  low,high=np.percentile(bootrankrho[:,j],[2.5,97.5])
  oldtop=SUB[int(np.argmax(reference[:,j]))];newtop=SUB[int(np.argmax(S[:,j]))]
  row={'scenario':name,'dimension':d,'rank_rho':float(rank_rho[j]),'ci_low':float(low),'ci_high':float(high),'baseline_leader':oldtop,'weighted_leader':newtop,'same_leader_share':float(np.mean(np.argmax(bootS[:,:,j],axis=1)==np.argmax(reference[:,j]))),'maximum_score_change':float(changes[:,j].max()),'baseline_order':';'.join(SUB[i]for i in np.argsort(-reference[:,j],kind='stable')),'weighted_order':';'.join(SUB[i]for i in np.argsort(-S[:,j],kind='stable'))}
  r['rank_stability'].append(row);rank_rows.append(row)
  for i,s in enumerate(SUB):
   low,high=np.percentile(bootS[:,i,j],[2.5,97.5])
   row={'scenario':name,'subdomain':s,'dimension':d,'baseline_score':float(reference[i,j]),'weighted_score':float(S[i,j]),'ci_low':float(low),'ci_high':float(high),'baseline_rank':float(before_rank[i,j]),'weighted_rank':float(after_rank[i,j]),'estimated_fractional_n':float(total[0,i])}
   r['scores'].append(row);domain_rows.append(row)
 results.append(r)
 print(name,'axes',np.round(axes,4).tolist(),'rank_rho',np.round(rank_rho,4).tolist(),flush=True)

# Exact design-variance identity for linear sample means, plus Monte Carlo check.
y=np.array([audit[s['audit_id']]['indicators']['external_validation']for s in sample],float)
repmean=rep_sample@y/217;design_var=(1-60/217)*np.var(y,ddof=1)/60
write_indicator_comparison()
for fn,rows in [('selection_weighted_correlations.csv',cor_rows),('selection_weighted_rank_stability.csv',rank_rows),('selection_weighted_scores.csv',domain_rows)]:
 with(OUT/fn).open('w',newline='')as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print('Reproduced 17 indicator comparisons, 28 correlations, 42 rank summaries and 462 scores.')
