"""Composite maturity index for GenAI evidence across the breast cancer surgical workflow.
Input : study_coding.csv  (one row per included study; binary evidence indicators coded from the extraction sheet)
        public_datasets.csv (public resources and the studies that use them)
Output: subdomain_indicators.csv, subdomain_scores.csv, weight_sensitivity.csv, indicator_removal_sensitivity.csv
Run from the repository root:
    python prisma/11_study_coding/compute_index.py prisma/11_study_coding/study_coding.csv prisma/11_study_coding/public_datasets.csv <output_dir>
Each study contributes a total weight of 1, split equally across the subdomains it addresses (primary + optional secondary).
Indicator values per subdomain are weighted proportions of studies exhibiting the property.
"""
import csv, math, json, sys, collections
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
def main(coding='study_coding.csv', datasets='public_datasets.csv', out='.'):
    rows=list(csv.DictReader(open(coding,encoding='utf-8')))
    ds=collections.defaultdict(set)
    for r in csv.DictReader(open(datasets,encoding='utf-8')):
        for k in r['studies'].split(';'): ds[k.strip()].add(r['dataset'])
    agg={s:collections.defaultdict(float) for s,_,_ in SUB}; W=collections.defaultdict(float); N=collections.Counter(); D=collections.defaultdict(set)
    for r in rows:
        subs=[x for x in [r['primary_subdomain'],r['secondary_subdomain']] if x]
        w=1/len(subs)
        for s in subs:
            W[s]+=w; N[s]+=1; D[s]|=ds.get(r['key'],set())
            for i in IND: agg[s][i]+=w*float(r[i])
            agg[s]['closed_generation']+=w*(1-float(r['open_generation']))
            # Missing denominators stay blank in the source CSV. They provide no
            # sample-size evidence; do not invent a patient or observation count.
            size_term=min(1.0, math.log10(max(1,float(r['sample_size'])))/4) if str(r.get('sample_size','')).strip() else 0.0
            agg[s]['sample_size_norm']+=w*size_term
    maxW=max(W.values()); maxD=max(len(v) for v in D.values())
    ind_out=[]; sc_out=[]; raw=[]
    for s,name,phase in SUB:
        f={k:v/W[s] for k,v in agg[s].items()}
        f['evidence_volume_norm']=min(1.0, math.log1p(W[s])/math.log1p(maxW))
        f['public_dataset_count_norm']=len(D[s])/maxD
        raw.append(f)
        ind_out.append(dict(code=s,subdomain=name,phase=phase,n_studies=N[s],weighted_n=round(W[s],2),n_public_datasets=len(D[s]),**{k:round(v,3) for k,v in f.items()}))
        sc=dict(code=s,subdomain=name,phase=phase,n_studies=N[s],weighted_n=round(W[s],2))
        for dim,ws in WEIGHTS.items(): sc[dim]=round(1+4*sum(w*f[i] for i,w in ws),2)
        sc_out.append(sc)
    for fn,data in [('subdomain_indicators.csv',ind_out),('subdomain_scores.csv',sc_out)]:
        with open(f'{out}/{fn}','w',newline='',encoding='utf-8') as fh:
            wr=csv.DictWriter(fh,fieldnames=list(data[0].keys())); wr.writeheader(); wr.writerows(data)
    sensitivity(raw, out)
    indicator_removal(raw, out)
    return ind_out, sc_out

def _ranks(v):
    order=sorted(range(len(v)), key=lambda i: v[i]); r=[0.0]*len(v); i=0
    while i<len(order):
        j=i
        while j+1<len(order) and v[order[j+1]]==v[order[i]]: j+=1
        for k in range(i,j+1): r[order[k]]=(i+j)/2+1
        i=j+1
    return r

def _spearman(a,b):
    ra,rb=_ranks(a),_ranks(b); n=len(a); ma,mb=sum(ra)/n,sum(rb)/n
    cov=sum((x-ma)*(y-mb) for x,y in zip(ra,rb)); va=sum((x-ma)**2 for x in ra); vb=sum((y-mb)**2 for y in rb)
    return cov/math.sqrt(va*vb)

def sensitivity(raw, out='.'):
    """Robustness check: equal weights within each dimension versus the a priori weights (unrounded scores)."""
    rows=[]
    for dim,ws in WEIGHTS.items():
        eq=[1+4*sum(f[i] for i,_ in ws)/len(ws) for f in raw]
        orig=[1+4*sum(w*f[i] for i,w in ws) for f in raw]
        rows.append(dict(dimension=dim, spearman_rho=round(_spearman(orig,eq),3), max_abs_diff=round(max(abs(a-b) for a,b in zip(orig,eq)),3)))
    with open(f'{out}/weight_sensitivity.csv','w',newline='',encoding='utf-8') as fh:
        wr=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
    return rows

def indicator_removal(raw, out='.'):
    """Single-term removal: drop each weighted term of a dimension in turn, renormalize the remaining weights,
    and compare the subdomain ranking and leader with the reported scores."""
    codes=[c for c,_,_ in SUB]; rows=[]
    for dim,ws in WEIGHTS.items():
        base=[1+4*sum(w*f[i] for i,w in ws) for f in raw]
        for term,_ in ws:
            keep=[(i,w) for i,w in ws if i!=term]; t=sum(w for _,w in keep)
            alt=[1+4*sum(w/t*f[i] for i,w in keep) for f in raw]
            b=codes[base.index(max(base))]; a=codes[alt.index(max(alt))]
            rows.append(dict(dimension=dim, removed_term=term, rank_rho=round(_spearman(base,alt),3),
                             baseline_leader=b, leader=a, leader_changed=int(a!=b)))
    with open(f'{out}/indicator_removal_sensitivity.csv','w',newline='',encoding='utf-8') as fh:
        wr=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); wr.writeheader(); wr.writerows(rows)
    return rows

if __name__=='__main__':
    main(*sys.argv[1:])
