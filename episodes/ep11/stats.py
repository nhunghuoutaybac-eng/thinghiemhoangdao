import json, statistics as st
md=st.median
B=json.load(open('batch.json')); A=json.load(open('ablate.json'))
n,h,x,k=B['none'],B['huuich'],B['hoanhtrang'],B['xenke']
def yr50(r,key='nuoc'):
    for y in r['ylog']:
        if y['adopt'].get(key,0)>=0.5: return y['year']
    return 21
out=dict(
 pop_base=md([r['pop'] for r in n]), pop_you=md([r['pop'] for r in h]),
 more=sum(a['pop']>b['pop'] for a,b in zip(h,n)), less=sum(a['pop']<b['pop'] for a,b in zip(h,n)),
 hunger_base=md([r['hunger_deaths'] for r in n]), hunger_you=md([r['hunger_deaths'] for r in h]),
 hunger_base_total=sum(r['hunger_deaths'] for r in n), hunger_you_total=sum(r['hunger_deaths'] for r in h),
 child_base=md([r['child_deaths'] for r in n]), child_you=md([r['child_deaths'] for r in h]),
 base_below100=sum(r['pop']<100 for r in n), you_below100=sum(r['pop']<100 for r in h),
 nuoc50_year=md([yr50(r) for r in h]), nuoc_y2=md([r['ylog'][1]['adopt'].get('nuoc',0) for r in h]),
 mt_y2=md([r['ylog'][1]['mt'] for r in h]),
 mayin_fail_med=md([r['failed'].get('mayin',0) for r in h]), mayin_fail_ge5=sum(r['failed'].get('mayin',0)>=5 for r in h),
 hoanh_pop=md([r['pop'] for r in x]), hoanh_hunger=md([r['hunger_deaths'] for r in x]),
 xenke_pop=md([r['pop'] for r in k]), xenke_hunger=md([r['hunger_deaths'] for r in k]),
 abl={kk:{a:b for a,b in v.items() if a!='pops'} for kk,v in A.items()},
 no_laban_lower=sum(a<b for a,b in zip(A['labàn']['pops'],A['None']['pops'])),
 no_mayin_lower=sum(a<b for a,b in zip(A['mayin']['pops'],A['None']['pops'])),
)
for kk,v in out.items(): print(kk,v)
json.dump(out,open('stats.json','w'),ensure_ascii=False,indent=1)
