import json, statistics as st
md = st.median
B = json.load(open('batch.json')); R = json.load(open('run.json')); H = R['hist']; S = R['snaps']
def g(k, R_):
    b = [x['broke_m'] for x in R_ if x['broke_m']]
    l = [x['lost1_m'] for x in R_ if x['lost1_m']]
    return dict(broke=len(b), broke_med=md(b) if b else None, final_med=round(md([x['final'] for x in R_])),
                final_lt80=sum(x['final'] < 80 for x in R_), last=sum(1 for x in R_ if x['last_m']), final101=sum(x['final_rank'] == 101 for x in R_),
                lost1=len(l), lost1_med=md(l) if l else None, rank_med=md([x['final_rank'] for x in R_]), lent_med=round(md([x['lent'] for x in R_])),
                spend_med=round(md([x['spend'] for x in R_])), repaid_med=round(md([x['repaid'] for x in R_])), asks_med=md([x['asks'] for x in R_]),
                inv_med=round(md([x['inv'] for x in R_])), invback_med=round(md([x['inv_back'] for x in R_])),
                inv_net_pos=sum(x['inv_back'] > x['inv'] for x in R_), quit=sum(1 for x in R_ if x['quit_m']), sold=sum(1 for x in R_ if x['sold_m']),
                nw36_med=round(md([x['nw36'] for x in R_])), nw60_med=round(md([x['nw60'] for x in R_])), rank1_end=sum(x['final_rank'] == 1 for x in R_),
                ge5000=sum(x['final'] >= 5000 for x in R_))
out = {k: g(k, v) for k, v in B.items()}
# chi tiết seed 44
ev = R['events']
out['run'] = dict(
    m1=H[0], max_other_m1=max(S[0][1:]), last_rank1=max(h['m'] for h in H if h['rank'] == 1),
    know={m: H[m - 1]['know'] for m in (1, 3, 6, 7, 12, 18)}, asks_y1=H[11]['asks'], gives_y1=H[11]['gives'], lent_y1=H[11]['lent'],
    spend={m: H[m - 1]['spend'] for m in (1, 2, 6, 14, 24, 48, 60, 96, 120)},
    nw={m: H[m - 1]['nw'] for m in (1, 12, 24, 36, 48, 60, 72, 84, 96, 120)}, cash={m: H[m - 1]['cash'] for m in (12, 24, 36, 47, 48, 50)},
    rank={m: H[m - 1]['rank'] for m in (71, 72, 73, 78, 84, 86, 90, 94, 96, 120)},
    lan_end=S[-1][66], lan_rank_end=1 + sum(x > S[-1][66] for x in S[-1]), lan_start=S[0][66], lan_got=R['got'][66], lan_inc=R['inc'][66], lan_frac=R['frac'][66],
    tung_got=R['got'][62], tung_asked=R['asked'][62], tung_end=S[-1][62], tung_start=S[0][62],
    total_got_people=sum(1 for x in R['got'] if x > 0),
    house_loss=2500 - 2125, car_loss=1000 - 212,
)
x = [r for r in B['main'] if r['seed'] == 44][0]
out['run'].update({k: x[k] for k in ('spend', 'lent', 'repaid', 'inv', 'inv_back', 'asks', 'gives', 'refused', 'pitches', 'inv_n', 'inv_win', 'inv_lose', 'inv_even', 'peak_spend', 'broke_m', 'lost1_m', 'half_m', 'last_m', 'quit_m', 'back_m', 'sold_m')})
json.dump(out, open('stats.json', 'w'), ensure_ascii=False, indent=1)
for k, v in out.items(): print(k, v)
