"""Thí nghiệm 09: Sẽ ra sao nếu bạn TỐT VỚI TẤT CẢ MỌI NGƯỜI?
Mô hình (giả định, công khai trong video):
- Thị trấn 100 người + bạn. Mỗi ngày mỗi người gặp ngẫu nhiên 3 người. Mỗi lần gặp, mỗi bên chọn giúp hay không:
  giúp thì người giúp mất 1 đồng, người được giúp nhận 3 đồng.
- Ba kiểu người: TỐT BỤNG (luôn giúp), SÒNG PHẲNG (giúp, trừ khi lần gặp trước người kia không giúp mình),
  ÍCH KỶ (không bao giờ giúp). Bạn: luôn tốt bụng, không bao giờ đổi.
- 5% lần định giúp nhưng không giúp được (bận, quên) -> người kia ghi nhớ là bị từ chối.
- Cuối mỗi tháng (30 ngày), mỗi người dân so với một người ngẫu nhiên: nếu tháng đó người kia kiếm nhiều hơn,
  có khả năng bắt chước kiểu sống của người kia (bạn thì không đổi). 1% người mới chuyển đến mỗi tháng mang kiểu ngẫu nhiên.
python3 kind.py SEED -> run.json ; python3 kind.py batch -> batch.json"""
import random, json, sys, os, statistics as st
D = os.path.dirname(os.path.abspath(__file__))
N, DAYS, MEET, ERR = 100, 365, 3, 0.05
MIX = dict(K=0.30, S=0.40, I=0.30)

def run(seed, full=False, err=ERR, you_type='K', mix=MIX, gossip=False):
    r = random.Random(seed)
    P = N + 1
    strat = ['K'] + [None] * N
    pool = ['K'] * round(N * mix['K']) + ['S'] * round(N * mix['S'])
    pool += ['I'] * (N - len(pool)); r.shuffle(pool)
    strat[1:] = pool; strat[0] = you_type
    coins = [100.0] * P; month = [0.0] * P
    mem = [dict() for _ in range(P)]  # mem[a][b] = b đã giúp a lần gặp trước?
    rep = [True] * P  # tiếng tăm (chỉ dùng khi gossip)
    hist, you_log, months, snaps = [], [], [], []
    you_help_given = you_help_got = 0; refused_by = 0; exploited = 0
    first = dict()
    def decide(a, b):
        s = strat[a]
        if s == 'K': return True
        if s == 'I': return False
        if gossip: return rep[b] and mem[a].get(b, True)
        return mem[a].get(b, True)
    for day in range(1, DAYS + 1):
        dgot = dgive = 0
        for _ in range(MEET):
            idx = list(range(P)); r.shuffle(idx)
            for k in range(0, P - 1, 2):
                a, b = idx[k], idx[k + 1]
                ha, hb = decide(a, b), decide(b, a)
                if ha and r.random() < err: ha = False
                if hb and r.random() < err: hb = False
                for x, y, h in ((a, b, ha), (b, a, hb)):
                    if h:
                        coins[x] -= 1; coins[y] += 3; month[x] -= 1; month[y] += 3
                    mem[y][x] = h; rep[x] = h
                    if x == 0 and h: you_help_given += 1; dgive += 1
                    if y == 0:
                        if h: you_help_got += 1; dgot += 1
                        else:
                            refused_by += 1
                            if strat[x] == 'I': exploited += 1
        cnt = {s: strat[1:].count(s) for s in 'KSI'}
        order = sorted(range(P), key=lambda i: -coins[i])
        rank = order.index(0) + 1
        avg = {s: (st.mean(coins[i] for i in range(1, P) if strat[i] == s) if cnt[s] else None) for s in 'KSI'}
        if full: snaps.append((coins[:], strat[:]))
        hist.append(dict(day=day, you=round(coins[0], 1), rank=rank, cnt=cnt, avg={k: (round(v, 1) if v else None) for k, v in avg.items()},
                         top=round(coins[order[0]], 1), top_type=strat[order[0]] if order[0] else 'YOU', got=dgot, give=dgive,
                         mean=round(st.mean(coins[1:]), 1)))
        if day % 30 == 0:
            ms = dict(day=day, earn_you=month[0], earn={s: (round(st.mean(month[i] for i in range(1, P) if strat[i] == s), 1) if cnt[s] else None) for s in 'KSI'})
            new = strat[:]
            mx = max(month) - min(month) or 1
            switches = 0
            for i in range(1, P):
                j = r.randrange(P)
                if j != i and month[j] > month[i] and r.random() < (month[j] - month[i]) / mx:
                    if new[i] != strat[j]: switches += 1
                    new[i] = strat[j]
                if r.random() < 0.01: new[i] = r.choice('KSI')
            strat = new; strat[0] = you_type
            ms['switches'] = switches; ms['cnt_after'] = {s: strat[1:].count(s) for s in 'KSI'}
            months.append(ms)
            month = [0.0] * P
    H = hist
    out = dict(seed=seed, final=H[-1]['you'], final_rank=H[-1]['rank'], best_rank=min(h['rank'] for h in H),
               worst_rank=max(h['rank'] for h in H), worst_day=max(H, key=lambda h: (h['rank'], -h['day']))['day'],
               cnt_end=H[-1]['cnt'], I_peak=max(h['cnt']['I'] for h in H), I_peak_day=max(H, key=lambda h: h['cnt']['I'])['day'],
               K_min=min(h['cnt']['K'] for h in H), mean_end=H[-1]['mean'], top_end=H[-1]['top'], top_type=H[-1]['top_type'],
               given=you_help_given, got=you_help_got, refused=refused_by, exploited=exploited,
               rank30=H[29]['rank'], rank90=H[89]['rank'], rank180=H[179]['rank'])
    if full:
        out['hist'] = H; out['months'] = months
        out['coins'] = [[round(x) for x in c] for c, _ in snaps]; out['strats'] = [''.join(sv) for _, sv in snaps]
        json.dump(out, open(os.path.join(D, 'run.json'), 'w'), ensure_ascii=False)
    return out

md = st.median
def summary(R, tag=''):
    print(tag, 'final_rank med', md([r['final_rank'] for r in R]), 'rank1', sum(r['final_rank'] == 1 for r in R),
          'top10', sum(r['final_rank'] <= 10 for r in R), 'bottom half', sum(r['final_rank'] > 51 for r in R),
          'rank30 med', md([r['rank30'] for r in R]), 'worst med', md([r['worst_rank'] for r in R]),
          'I peak med', md([r['I_peak'] for r in R]), 'I end med', md([r['cnt_end']['I'] for r in R]),
          'K end med', md([r['cnt_end']['K'] for r in R]), 'S end med', md([r['cnt_end']['S'] for r in R]))

if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'batch':
        R = [run(s) for s in range(1, 61)]
        json.dump(R, open(os.path.join(D, 'batch.json'), 'w'), ensure_ascii=False)
        summary(R, 'K')
        for r in R: print(r['seed'], r['final_rank'], r['rank30'], r['rank90'], r['rank180'], r['worst_rank'], r['worst_day'], r['cnt_end'], r['I_peak'], r['I_peak_day'], r['top_type'])
    elif a == 'variants':
        for yt in ('S', 'I'):
            summary([run(s, you_type=yt) for s in range(1, 61)], 'you=' + yt)
        summary([run(s, err=0.0) for s in range(1, 61)], 'err0')
        summary([run(s, gossip=True) for s in range(1, 61)], 'gossip')
    else:
        r = run(int(a), full=True); [r.pop(k) for k in ('hist', 'months', 'coins', 'strats')]; print(r)
