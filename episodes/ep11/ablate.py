import json, statistics as st, sys
from multiprocessing import Pool
from xuyen import run, STRAT
md=st.median
def job(a):
    k,s=a
    o=[x for x in STRAT['huuich'] if x!=k] if k else STRAT['huuich']
    r=run(s,'huuich',order=o)
    return k,s,r['pop'],r['hunger_deaths'],r['child_deaths'],r['ylog'][2]['mt'],r['ylog'][4]['adopt'].get('nuoc',0)
ks=[None]+STRAT['huuich']
with Pool(4) as p: R=p.map(job,[(k,s) for k in ks for s in range(1,61)])
out={}
for k in ks:
    rr=[r for r in R if r[0]==k]
    out[str(k)]=dict(pop=md([r[2] for r in rr]),hunger=md([r[3] for r in rr]),child=md([r[4] for r in rr]),mt3=md([r[5] for r in rr]),nuoc5=md([r[6] for r in rr]), pops=[r[2] for r in rr])
    print(k,{a:b for a,b in out[str(k)].items() if a!='pops'})
json.dump(out,open('ablate.json','w'))
