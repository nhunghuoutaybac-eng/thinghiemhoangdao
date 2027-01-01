import json, statistics as st
from multiprocessing import Pool
import immortal as I
V = {'main': {}, 'open': {'open_loss': 1.0}, 'spread': {'spread': 3}, 'safe': {'mu': 0.0, 'sd': 0.0, 'crisis_loss': 0.0}, 'save30': {'save': 0.30}}
def run(a):
    k, s = a
    o = I.sim(s, p=V[k], track=(k == 'main'))
    if k == 'main':
        E = o['events']; Y = o['years']
        o['nf_c'] = [round(st.mean(x['nf'] for x in Y[c:c+100]), 2) for c in range(0, 500, 100)]
        o['rank_c'] = [Y[c-1]['rank'] for c in (100, 200, 300, 400, 500)]
        o['ratio_end'] = round(Y[-1]['w'] / max(sorted([Y[-1]['top']])[0], 1e-9), 3)
        o['med_end'] = Y[-1]['med']
        del o['years'], o['events']
    return k, o
if __name__ == '__main__':
    jobs = [(k, s) for k in V for s in range(1, 61)]
    with Pool(4) as P: res = P.map(run, jobs)
    B = {k: [o for kk, o in res if kk == k] for k in V}
    json.dump(B, open('batch.json', 'w'))
    for k, v in B.items():
        md = lambda f: st.median([x[f] for x in v if x[f] is not None])
        print(k, 'rank1_end', sum(x['rank'] == 1 for x in v), 'med_rank', md('rank'), 'wipes', md('wipes'), 'richyrs', md('richest_years'), 'first_rich', md('first_richest'),
              'lost', md('lost_friends'), 'total', md('friend_total'), 'zero_yrs', md('zero_years'), 'w', round(md('w'), 1), 'worst_after', md('worst_after'))
