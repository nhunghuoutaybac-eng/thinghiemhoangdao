"""Thí nghiệm 10: Sẽ ra sao nếu bạn MAY MẮN hơn mọi người 1%?
Mô hình (giả định, công khai trong video) – trò chơi tung đồng xu kiểu "yard-sale":
- Thị trấn 100 người + bạn, ai cũng bắt đầu với 100 đồng xu.
- Mỗi ngày mọi người được ghép đôi ngẫu nhiên, mỗi cặp tung 1 đồng xu. Tiền cược = STAKE (10%) số xu của người NGHÈO hơn
  trong cặp. Thắng thì lấy tiền cược của người kia.
- Mọi người thắng 50%. Bạn thắng 51% (may mắn hơn 1%).
python3 luck.py SEED -> run.json ; python3 luck.py batch"""
import random, json, sys, os, statistics as st
D = os.path.dirname(os.path.abspath(__file__))
N, DAYS, STAKE = 100, 365, 0.10

def run(seed, full=False, p_you=0.51, days=DAYS, stake=STAKE, tax=0.0):
    r = random.Random(seed)
    P = N + 1
    c = [100.0] * P
    H, snaps = [], []
    W = [0, 0]; WM = []
    for day in range(1, days + 1):
        idx = list(range(P)); r.shuffle(idx)
        for k in range(0, P - 1, 2):
            a, b = idx[k], idx[k + 1]
            bet = stake * min(c[a], c[b])
            pa = p_you if a == 0 else (1 - p_you if b == 0 else 0.5)
            win = r.random() < pa
            if win: c[a] += bet; c[b] -= bet
            else: c[a] -= bet; c[b] += bet
            if a == 0 or b == 0:
                yw = win if a == 0 else not win
                W[0] += yw; W[1] += 1
        if tax and day % 30 == 0:
            tot = sum(c) * tax; c = [x * (1 - tax) + tot / P for x in c]
        order = sorted(range(P), key=lambda i: -c[i])
        tot = sum(c); s = sorted(c, reverse=True)
        H.append(dict(day=day, you=round(c[0], 2), rank=1 + sum(x > c[0] for x in c), top=round(s[0], 1), top_id=order[0],
                      top1=round(s[0] / tot * 100, 1), top10=round(sum(s[:10]) / tot * 100, 1),
                      under10=sum(x < 10 for x in c), under1=sum(x < 1 for x in c), under100=sum(x < 100 for x in c),
                      bottom50=round(sum(s[-50:]) / tot * 100, 1), wins=W[0], games=W[1]))
        if full: snaps.append([round(x, 1) for x in c])
    h = H[-1]
    out = dict(seed=seed, final=h['you'], final_rank=h['rank'], best_rank=min(x['rank'] for x in H),
               best_day=min(H, key=lambda x: (x['rank'], x['day']))['day'], worst_rank=max(x['rank'] for x in H),
               worst_day=max(H, key=lambda x: (x['rank'], -x['day']))['day'], top1=h['top1'], top10=h['top10'],
               under10=h['under10'], under1=h['under1'], under100=h['under100'], bottom50=h['bottom50'], top_end=h['top'],
               rank30=H[29]['rank'], rank90=H[min(89, days-1)]['rank'], rank180=H[min(179, days-1)]['rank'], you_min=min(x['you'] for x in H),
               you_max=max(x['you'] for x in H), max_day=max(H, key=lambda x: x['you'])['day'], wins=W[0], games=W[1])
    if full:
        out['hist'] = H; out['snaps'] = snaps
        json.dump(out, open(os.path.join(D, 'run.json'), 'w'), ensure_ascii=False)
    return out

md = st.median
def summary(R, tag=''):
    print(tag, 'final_rank med', md([x['final_rank'] for x in R]), 'rank1', sum(x['final_rank'] == 1 for x in R),
          'top10', sum(x['final_rank'] <= 10 for x in R), 'under100', sum(x['final'] < 100 for x in R),
          'final med', round(md([x['final'] for x in R]), 1), 'top1 med', md([x['top1'] for x in R]), 'top10 med', md([x['top10'] for x in R]),
          'under10 med', md([x['under10'] for x in R]), 'under100 med', md([x['under100'] for x in R]), 'bottom50', md([x['bottom50'] for x in R]),
          'best_rank med', md([x['best_rank'] for x in R]), 'ever top10', sum(x['best_rank'] <= 10 for x in R), 'ever1', sum(x['best_rank'] == 1 for x in R))

if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'batch':
        R = [run(s) for s in range(1, 61)]
        json.dump(R, open(os.path.join(D, 'batch.json'), 'w'), ensure_ascii=False)
        summary(R, 'p51')
        for x in R: print(x['seed'], x['final_rank'], round(x['final'],1), 'best', x['best_rank'], x['best_day'], 'worst', x['worst_rank'], x['worst_day'], 'r30/90/180', x['rank30'], x['rank90'], x['rank180'], 'max', round(x['you_max']), x['max_day'], 'top1', x['top1'])
    elif a == 'variants':
        for p in (0.5, 0.55, 0.6):
            summary([run(s, p_you=p) for s in range(1, 61)], 'p=%s' % p)
        summary([run(s, days=3650) for s in range(1, 61)], '10y')
        summary([run(s, stake=0.2) for s in range(1, 61)], 'stake20')
        summary([run(s, tax=0.02) for s in range(1, 61)], 'tax2')
    else:
        x = run(int(a), full=True); [x.pop(k) for k in ('hist', 'snaps')]; print(x)
