"""Sensitivity analyses of the composite maturity index.
(1) random perturbation of the within-dimension weights (Dirichlet draws),
(2) bootstrap resampling of the included studies (95% intervals of every score and of the axis correlations),
(3) leave-one-study-out recomputation.
Inputs: study_coding.csv, public_datasets.csv (same folder). Outputs: index_*.csv.
Run from the repository root:
    python prisma/11_study_coding/sensitivity_analyses.py prisma/11_study_coding <output_dir>"""
import csv, math, collections, sys, os, random
import numpy as np
from scipy.stats import spearmanr
D=sys.argv[1] if len(sys.argv)>1 else '.'
OUT=sys.argv[2] if len(sys.argv)>2 else D
SUB=['ID','TPA','MDT','SDM','SAS','MAR','AXL','REC','POC','COM','FUP']
IND=['patient_facing','patient_endpoint','personalized','source_controlled','extraction','faithfulness_audited','open_generation',
     'public_data','specialized','benchmarking','external_validation','workflow_proximity','integrated_pipeline','deployed',
     'real_clinical','human_eval','prospective']
W0={'Patient-centeredness':[('patient_facing',.45),('patient_endpoint',.30),('personalized',.25)],
 'Grounding & faithfulness':[('source_controlled',.35),('extraction',.25),('faithfulness_audited',.20),('closed_generation',.20)],
 'Data availability':[('public_data',.65),('public_dataset_count_norm',.35)],
 'Technical maturity':[('evidence_volume_norm',.20),('specialized',.30),('benchmarking',.25),('external_validation',.25)],
 'Workflow integration':[('workflow_proximity',.55),('integrated_pipeline',.25),('deployed',.20)],
 'Clinical validation':[('real_clinical',.25),('external_validation',.20),('human_eval',.20),('prospective',.15),('sample_size_norm',.20)]}
DIMS=list(W0)
rows=list(csv.DictReader(open(os.path.join(D,'study_coding.csv'),encoding='utf-8')))
ds=collections.defaultdict(set)
for r in csv.DictReader(open(os.path.join(D,'public_datasets.csv'),encoding='utf-8')):
    for k in r['studies'].split(';'): ds[k.strip()].add(r['dataset'])
def indicators(rs):
    agg={s:collections.defaultdict(float) for s in SUB}; W=collections.defaultdict(float); Ds=collections.defaultdict(set)
    for r in rs:
        subs=[x for x in [r['primary_subdomain'],r['secondary_subdomain']] if x]; w=1/len(subs)
        for s in subs:
            W[s]+=w; Ds[s]|=ds.get(r['key'],set())
            for i in IND: agg[s][i]+=w*float(r[i])
            agg[s]['closed_generation']+=w*(1-float(r['open_generation']))
            size_term=min(1.0,math.log10(max(1,float(r['sample_size'])))/4) if str(r.get('sample_size','')).strip() else 0.0
            agg[s]['sample_size_norm']+=w*size_term
    maxW=max(W.values()); maxD=max(len(v) for v in Ds.values()) or 1
    out={}
    for s in SUB:
        if W[s]==0: out[s]=None; continue
        f={k:v/W[s] for k,v in agg[s].items()}
        f['evidence_volume_norm']=min(1.0,math.log1p(W[s])/math.log1p(maxW))
        f['public_dataset_count_norm']=len(Ds[s])/maxD
        out[s]=f
    return out
def scores(F,Wt=W0):
    return {s:(None if F[s] is None else {d:1+4*sum(w*F[s][i] for i,w in Wt[d]) for d in DIMS}) for s in SUB}
AX=[('Data availability','Technical maturity'),('Technical maturity','Clinical validation'),('Grounding & faithfulness','Workflow integration'),('Patient-centeredness','Data availability')]
def axes(S):
    ok=[s for s in SUB if S[s] is not None]
    return [spearmanr([S[s][a] for s in ok],[S[s][b] for s in ok])[0] for a,b in AX]
F0=indicators(rows); S0=scores(F0); ax0=axes(S0)
rng=np.random.default_rng(2026); random.seed(2026)
# (1) weight perturbation: each weight multiplied by a uniform factor in [0.5, 1.5] and renormalized (main analysis),
#     plus a stress test with weights drawn uniformly from the simplex (Dirichlet(1))
NW=10000
def perturb(kind):
    rho=collections.defaultdict(list); axw=[]
    for _ in range(NW):
        if kind=='pm50':
            Wt={}
            for d in DIMS:
                v=np.array([w for _,w in W0[d]])*rng.uniform(0.5,1.5,len(W0[d])); v=v/v.sum()
                Wt[d]=[(i,x) for (i,_),x in zip(W0[d],v)]
        else:
            Wt={d:[(i,x) for (i,_),x in zip(W0[d],rng.dirichlet(np.ones(len(W0[d]))))] for d in DIMS}
        S=scores(F0,Wt)
        for d in DIMS: rho[d].append(spearmanr([S0[s][d] for s in SUB],[S[s][d] for s in SUB])[0])
        axw.append(axes(S))
    return rho,np.array(axw)
rho50,axw=perturb('pm50'); rhoD,axD=perturb('dirichlet')
with open(os.path.join(OUT,'index_weight_perturbation.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['dimension','scheme','median_rank_rho','p5_rank_rho','min_rank_rho'])
    for lab,R in [('weights x U(0.5,1.5), renormalized',rho50),('stress test: Dirichlet(1) weights',rhoD)]:
        for d in DIMS: a=np.array(R[d]); w.writerow([d,lab,round(np.median(a),3),round(np.percentile(a,5),3),round(a.min(),3)])
# (2) bootstrap of studies
NB=2000; boot={(s,d):[] for s in SUB for d in DIMS}; axb=[]
for _ in range(NB):
    rs=[rows[i] for i in rng.integers(0,len(rows),len(rows))]
    S=scores(indicators(rs))
    for s in SUB:
        if S[s] is not None:
            for d in DIMS: boot[(s,d)].append(S[s][d])
    axb.append(axes(S))
axb=np.array(axb)
with open(os.path.join(OUT,'index_bootstrap_ci.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['subdomain','dimension','score','ci_low','ci_high','n_resamples'])
    for s in SUB:
        for d in DIMS:
            a=np.array(boot[(s,d)]); w.writerow([s,d,round(S0[s][d],2),round(np.percentile(a,2.5),2),round(np.percentile(a,97.5),2),len(a)])
# (3) leave-one-study-out
loo=[]
for k in range(len(rows)):
    rs=rows[:k]+rows[k+1:]; S=scores(indicators(rs))
    for s in SUB:
        if S[s] is None: continue
        for d in DIMS: loo.append((rows[k]['key'],s,d,abs(S[s][d]-S0[s][d])))
with open(os.path.join(OUT,'index_leave_one_out.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['subdomain','dimension','max_abs_change','most_influential_study'])
    for s in SUB:
        for d in DIMS:
            m=max((x for x in loo if x[1]==s and x[2]==d),key=lambda x:x[3]); w.writerow([s,d,round(m[3],2),m[0]])
with open(os.path.join(OUT,'index_axis_correlations.csv'),'w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['pair','rho','weight_perturbation_p2.5','weight_perturbation_p97.5','share_same_sign_weights','bootstrap_p2.5','bootstrap_p97.5','share_same_sign_bootstrap'])
    for j,(a,b) in enumerate(AX):
        sw=np.mean(np.sign(axw[:,j])==np.sign(ax0[j])); sb=np.mean(np.sign(axb[:,j])==np.sign(ax0[j]))
        w.writerow([f'{a} vs {b}',round(ax0[j],2),round(np.percentile(axw[:,j],2.5),2),round(np.percentile(axw[:,j],97.5),2),round(sw,3),
                    round(np.nanpercentile(axb[:,j],2.5),2),round(np.nanpercentile(axb[:,j],97.5),2),round(sb,3)])
print('done')
