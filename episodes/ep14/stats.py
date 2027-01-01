import json, statistics as st
import immortal as I
md = st.median
B = json.load(open('batch.json'))
o = I.sim(1); Y = o['years']
json.dump(o, open('run.json', 'w'))
M = B['main']
S = {}
def cnt(v, f): return sum(1 for x in v if f(x))
for k, v in B.items():
    S[k] = dict(rank1_end=cnt(v, lambda x: x['rank'] == 1), ever_rich=cnt(v, lambda x: x['first_richest']), med_rank=md([x['rank'] for x in v]),
                wipes=md([x['wipes'] for x in v]), wipes_max=max(x['wipes'] for x in v), wipes_min=min(x['wipes'] for x in v),
                first_rich=md([x['first_richest'] for x in v if x['first_richest']]), richyrs=md([x['richest_years'] for x in v]),
                lost=md([x['lost_friends'] for x in v]), total=md([x['friend_total'] for x in v]), zero=md([x['zero_years'] for x in v]),
                zero50=cnt(v, lambda x: x['zero_years'] >= 50), fell_half=cnt(v, lambda x: x['first_richest'] and x['worst_after'] > 50),
                w_med=round(md([x['w'] for x in v]), 1))
S['main']['nf_c'] = [round(md([x['nf_c'][i] for x in M]), 2) for i in range(5)]
S['main']['lanfam'] = cnt(M, lambda x: x['lanfam_friends'] > 0)
S['main']['lan_death_med'] = md([x['lan_death'] for x in M if x['lan_death']])
# seed 1
rk = [x['rank'] for x in Y]
zs, best = 0, (0, 0)
for x in Y:
    zs = zs + 1 if x['nf'] == 0 else 0
    if zs > best[0]: best = (zs, x['y'])
E = o['events']
S['run'] = dict(total=o['friend_total'], lost=o['lost_friends'], zero=o['zero_years'], longest_zero=best, lost_by46=cnt(E, lambda e: e['k'] == 'friend_dies' and e['y'] <= 46),
                friends_by8=cnt(E, lambda e: e['k'] == 'friend' and e['y'] <= 8), first_rich=o['first_richest'], richyrs=o['richest_years'],
                last_not1=[x['y'] for x in Y if x['rank'] != 1][-1], w_end=round(Y[-1]['w'], 1), med_end=Y[-1]['med'], ratio_med=round(Y[-1]['w'] / Y[-1]['med']),
                nf_c=[round(st.mean(x['nf'] for x in Y[c:c + 100]), 2) for c in range(0, 500, 100)], crises=len(o['crisis_years']), risks=len(o['risk_years']),
                risks_88_154=[y for y in o['risk_years'] if 88 <= y <= 154], lan_fam_end=Y[-1]['fam_w'])
json.dump(S, open('stats.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(S, ensure_ascii=False, indent=0))
