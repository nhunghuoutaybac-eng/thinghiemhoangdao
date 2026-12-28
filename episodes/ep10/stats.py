import json, statistics as st, sys
sys.argv=['x']; from luck import run
md=st.median
def full(seed, **kw):
    import luck, random
    return run(seed, **kw)
out={}
for name,kw in (('p51',{}),('p50',dict(p_you=0.5)),('p55',dict(p_you=0.55)),('p60',dict(p_you=0.6)),('y10',dict(days=3650))):
    R=[run(s,**kw) for s in range(1,61)]
    out[name]=dict(final_rank=md([r['final_rank'] for r in R]), rank1=sum(r['final_rank']==1 for r in R),
      top10=sum(r['final_rank']<=10 for r in R), tophalf=sum(r['final_rank']<=50 for r in R),
      below100=sum(r['final']<100 for r in R), final_coins=round(md([r['final'] for r in R]),1),
      under100=md([r['under100'] for r in R]), under10=md([r['under10'] for r in R]),
      top10share=md([r['top10'] for r in R]), bottom50share=md([r['bottom50'] for r in R]),
      top1share=md([r['top1'] for r in R]), top_end=round(md([r['top_end'] for r in R]),1),
      rank30=md([r['rank30'] for r in R]), rank90=md([r['rank90'] for r in R]), rank180=md([r['rank180'] for r in R]),
      max_ge200=sum(r['you_max']>=200 for r in R),
      max200_then_below100=sum(r['you_max']>=200 and r['final']<100 for r in R))
    print(name,out[name])
json.dump(out,open('stats.json','w'),ensure_ascii=False,indent=1)
