import json, statistics as st, sys
sys.argv=['x']; from kind import run
md=st.median
out={}
for name,kw in (('K',{}),('S',dict(you_type='S')),('I',dict(you_type='I')),('err0',dict(err=0.0))):
    R=[run(s,**kw) for s in range(1,61)]
    out[name]=dict(rank30=md([r['rank30'] for r in R]),rank90=md([r['rank90'] for r in R]),rank180=md([r['rank180'] for r in R]),
      final=md([r['final_rank'] for r in R]),top10=sum(r['final_rank']<=10 for r in R),top3=sum(r['final_rank']<=3 for r in R),
      rank1=sum(r['final_rank']==1 for r in R),tophalf=sum(r['final_rank']<=50 for r in R),bottom10ever=sum(r['worst_rank']>=92 for r in R),
      last_ever=sum(r['worst_rank']>=100 for r in R),top10_d30=sum(r['rank30']<=10 for r in R),
      coins=md([r['final'] for r in R]),mean_end=md([r['mean_end'] for r in R]),
      Ipeak=md([r['I_peak'] for r in R]),Ipeakday=md([r['I_peak_day'] for r in R]),Iend=md([r['cnt_end']['I'] for r in R]),
      Kmin=md([r['K_min'] for r in R]),Kend=md([r['cnt_end']['K'] for r in R]),Send=md([r['cnt_end']['S'] for r in R]),
      Imore_d61=None)
    print(name,out[name])
json.dump(out,open('stats.json','w'),ensure_ascii=False,indent=1)
