import json, statistics as st, random, sys
sys.path.insert(0, '.'); import goals as G
md = st.median
B = json.load(open('batch.json')); R = json.load(open('run.json')); Dd = R['days']
out = {}
def summ(v):
    k = [x['kept'] for x in v]
    hd = [x['half_day'] + 1 for x in v if x['half_day'] is not None]
    return dict(mean=round(st.mean(k), 2), med=md(k), dist={q: k.count(q) for q in range(11) if k.count(q)}, half_n=len(hd), half_med=md(hd) if hd else None,
                first_med=md([x['first_drop'] + 1 for x in v if x['first_drop'] is not None]) if any(x['first_drop'] is not None for x in v) else None,
                done_med=md([x['total_done'] for x in v]))
for k, v in B.items():
    if k != 'town': out[k] = summ(v)
out['town'] = B['town']
out['per_goal_main'] = {G.GOALS[g][0]: sum(g in x['kept_g'] for x in B['main']) for g in range(10)}
out['per_goal_grad'] = {G.GOALS[g][0]: sum(g in x['kept_g'] for x in B['gradual']) for g in range(10)}
out['ex_done0_main'] = sum(x['done']['0'] == 0 if isinstance(list(x['done'].keys())[0], str) else x['done'][0] == 0 for x in B['main'])
out['ex_drop_med_main'] = md([x['drop_day'].get('0', x['drop_day'].get(0, 998)) + 1 for x in B['main']])
out['ex_alone_drop'] = [x['drop_day'] for x in B['ex'] if x['drop_day']][:3]
# seed 53
def row(d): return Dd[d]['row']
out['run'] = dict(
    day1_done=sum(1 for v in row(0).values() if v == 1), day1_W=Dd[0]['W'], day1_M=Dd[0]['M'],
    day1_list=[G.GOALS[int(g)][0] for g, v in row(0).items() if v == 1],
    active={d + 1: Dd[d]['active'] for d in (0, 4, 9, 30, 100, 269, 290, 364)},
    M={d + 1: Dd[d]['M'] for d in (0, 6, 13, 29, 31, 59, 180, 269, 290, 364)},
    bad=sum(x['bad'] for x in Dd),
    drops=sorted((d + 1, G.GOALS[int(g)][0]) for g, d in R['drop_day'].items()),
    habit={G.GOALS[int(g)][0]: d + 1 for g, d in R['habit_day'].items()},
    done={G.GOALS[int(g)][0]: v for g, v in R['done'].items()}, total_done=R['total_done'],
)
# chuyện gì xảy ra trước ngày 271 và 292
for g, d in R['drop_day'].items():
    if d > 100:
        seg = [(x['d'] + 1, round(x['W'], 1), x['bad'], x['row'].get(g), round(x['s'][g], 2)) for x in Dd[d - 8:d + 1]]
        out['run'][f'before_drop_{G.GOALS[int(g)][0]}'] = seg
# ngày 1..14: số việc làm mỗi ngày
out['run']['done_per_day_2w'] = [sum(1 for v in Dd[d]['row'].values() if v == 1) for d in range(14)]
out['run']['done_per_day_end'] = [sum(1 for v in Dd[d]['row'].values() if v == 1) for d in range(355, 365)]
# thị trấn seed 53: người chỉ đặt 1 mục tiêu tập thể dục
T = R['town']
ppl, res = G.town(53)
cand = [i for i, p in enumerate(ppl) if p == [0]]
out['town53'] = dict(ex_only=[(i, res[i]['kept'], res[i]['done']) for i in cand],
                     byK={K: round(st.mean([x['kept'] for p, x in zip(ppl, res) if len(p) == K]), 2) for K in range(1, 11)},
                     ex_kept_byK={K: (sum(1 for p, x in zip(ppl, res) if len(p) == K and 0 in p and 0 in x['kept_g']), sum(1 for p in ppl if len(p) == K and 0 in p)) for K in range(1, 11)})
json.dump(out, open('stats.json', 'w'), ensure_ascii=False, indent=1)
for k, v in out.items(): print(k, v)
