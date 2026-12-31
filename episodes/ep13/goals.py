"""Thí nghiệm 13: Sẽ ra sao nếu bạn đặt 10 MỤC TIÊU NĂM MỚI?
Mô hình (giả định, công khai trong video), mỗi bước = 1 ngày, 1/1 → 31/12 (365 ngày):
- Thị trấn 1.000 người, mỗi người đặt K mục tiêu năm mới (K = 1..10, mỗi mức 100 người, chọn ngẫu nhiên trong 10 mục tiêu).
  Bạn đặt cả 10.
- Mỗi mục tiêu tốn "sức tự giác" mỗi ngày (cost). Thói quen càng lặp lại càng dễ: cost thực = cost × (1 − 0,8 × độ quen),
  độ quen tăng 5% khoảng cách mỗi lần làm, giảm 3% mỗi ngày bỏ.
- Sức tự giác mỗi ngày = 10 × động lực × ngẫu nhiên (±25%); 8% số ngày là ngày tệ (ốm, bận, mệt): chỉ còn 30%.
- Động lực: ngày 1/1 là 1,6 (hăng hái năm mới), mỗi ngày giảm dần về 1,0 (nửa đời 10 ngày); mùng 1 mỗi tháng +0,15 ("bắt đầu lại").
  Mỗi lần bỏ hẳn một mục tiêu: động lực −0,08 (nản lây sang các mục tiêu khác). Mỗi mục tiêu thành thói quen (độ quen ≥ 0,8): +0,03.
- Mỗi ngày làm các mục tiêu dễ nhất (cost thực thấp nhất) trước cho tới khi hết sức tự giác. Mục tiêu không làm = bỏ 1 ngày.
- Bỏ k ngày liên tiếp: hôm đó xác suất bỏ hẳn mục tiêu = 5% × k (bỏ hẳn thì không quay lại).
- "Giữ được" = cuối năm còn theo và làm ≥ 70% số ngày trong 60 ngày cuối.
Biến thể: (thêm dần) mỗi tháng thêm 1 mục tiêu theo thứ tự danh sách; chỉ 1 / 2 / 3 mục tiêu khó.
python3 goals.py SEED -> run.json ; python3 goals.py batch -> batch.json"""
import random, json, sys, os, math, statistics as st
D = os.path.dirname(os.path.abspath(__file__))
GOALS = [("TẬP THỂ DỤC", 3.0), ("ĐỌC SÁCH", 1.5), ("DẬY 6 GIỜ", 2.5), ("HỌC TIẾNG ANH", 2.0), ("BỎ TRÀ SỮA", 2.0),
         ("TIẾT KIỆM 50K", 1.0), ("NGỦ TRƯỚC 23H", 2.0), ("UỐNG ĐỦ NƯỚC", 1.0), ("VIẾT NHẬT KÝ", 1.5), ("BỚT LƯỚT MẠNG", 3.0)]
DAYS = 365
P = dict(base=6, red=0.7, gain=0.04, loss=0.95, ab=0.06, floor=0.9)
MONTH_START = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]  # chỉ số ngày (0 = 1/1)


def person(r, goals, log=False, gradual=False, never2=False):
    """goals: danh sách chỉ số mục tiêu. Trả về dict kết quả (+ nhật ký nếu log)."""
    n = len(goals)
    start = {g: (MONTH_START[min(k, 11)] if gradual else 0) for k, g in enumerate(goals)}
    s = {g: 0.0 for g in goals}; miss = {g: 0 for g in goals}; alive = {g: True for g in goals}
    done_days = {g: [] for g in goals}; drop_day = {}; habit_day = {}
    M = 1.6; ev = []; days = []
    for d in range(DAYS):
        if d in MONTH_START and d > 0: M += 0.15
        M = P['floor'] + (M - P['floor']) * 0.5 ** (1 / 10)
        bad = r.random() < 0.10
        W = P['base'] * M * math.exp(r.gauss(0, 0.3)) * (0.3 if bad else 1.0)
        act = [g for g in goals if alive[g] and d >= start[g]]
        cost = {g: GOALS[g][1] * (1 - P['red'] * s[g]) for g in act}
        order = sorted(act, key=lambda g: (-(miss[g] > 0) if never2 else 0, cost[g], g))
        left = W; did = set()
        for g in order:
            if cost[g] <= left:
                left -= cost[g]; did.add(g)
        row = {}
        for g in act:
            if g in did:
                s[g] += P['gain'] * (1 - s[g]); miss[g] = 0; done_days[g].append(d); row[g] = 1
                if g not in habit_day and s[g] >= 0.8:
                    habit_day[g] = d; M += 0.03; ev.append(dict(d=d, t='habit', g=g))
            else:
                s[g] *= P['loss']; miss[g] += 1; row[g] = 0
                if r.random() < P['ab'] * miss[g]:
                    alive[g] = False; drop_day[g] = d; M = max(0.5, M - 0.08); row[g] = -1
                    ev.append(dict(d=d, t='drop', g=g, run=miss[g]))
        if log:
            days.append(dict(d=d, M=round(M, 3), W=round(W, 2), bad=bad, row=row, active=sum(alive[g] for g in goals if d >= start[g]),
                             s={g: round(s[g], 3) for g in goals}))
    kept = [g for g in goals if alive[g] and sum(1 for x in done_days[g] if x >= DAYS - 60) >= 42]
    out = dict(n=n, kept=len(kept), kept_g=kept, alive=sum(alive.values()), drop_day=drop_day, habit_day=habit_day,
               done={g: len(done_days[g]) for g in goals}, total_done=sum(len(v) for v in done_days.values()),
               half_day=(sorted(drop_day.values())[n // 2 - 1] if len(drop_day) >= n // 2 and n >= 2 else None),
               first_drop=min(drop_day.values()) if drop_day else None)
    if log: out['days'] = days; out['events'] = ev
    return out


def town(seed, you_mode=None):
    r = random.Random(seed)
    people = []
    for K in range(1, 11):
        for _ in range(100):
            people.append(sorted(r.sample(range(10), K)))
    res = [person(random.Random(seed * 100003 + i), g) for i, g in enumerate(people)]
    return people, res


def you(seed, **kw):
    return person(random.Random(seed), list(range(10)), log=True, **kw)


if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'batch':
        B = {}
        for name, kw in (('main', {}), ('gradual', dict(gradual=True))):
            B[name] = [dict(seed=sd, **{k: v for k, v in you(sd, **kw).items() if k not in ('days', 'events')}) for sd in range(1, 61)]
        for name, gs in (('ex', [0]), ('ex_en', [0, 3]), ('hard3', [0, 2, 3]), ('ex_en_read', [0, 1, 3])):
            B[name] = [dict(seed=sd, **{k: v for k, v in person(random.Random(sd), gs).items()}) for sd in range(1, 61)]
        for K in (1, 2, 3, 5):
            B[f'k{K}'] = []
            for sd in range(1, 61):
                r = random.Random(sd * 7 + K)
                g = sorted(r.sample(range(10), K))
                B[f'k{K}'].append(dict(seed=sd, goals=g, **person(random.Random(sd), g)))
        # thị trấn: trung bình theo K trên 60 thị trấn
        TK = {K: [] for K in range(1, 11)}
        for sd in range(1, 61):
            ppl, res = town(sd)
            for p, x in zip(ppl, res): TK[len(p)].append(x['kept'])
        B['town'] = {K: dict(mean=round(st.mean(v), 3), all_kept=round(sum(x == K for x in v) / len(v), 3), zero=round(sum(x == 0 for x in v) / len(v), 3)) for K, v in TK.items()}
        json.dump(B, open(os.path.join(D, 'batch.json'), 'w'), ensure_ascii=False)
        md = st.median
        for k, v in B.items():
            if k == 'town':
                for K, x in v.items(): print('town', K, x)
                continue
            print(k, 'kept med', md([x['kept'] for x in v]), 'mean', round(st.mean([x['kept'] for x in v]), 2),
                  'dist', {q: sum(x['kept'] == q for x in v) for q in range(11)}, 'half_day med', md([x['half_day'] or 999 for x in v]),
                  'first_drop', md([x['first_drop'] or 999 for x in v]))
    else:
        sd = int(a); o = you(sd)
        ppl, res = town(sd)
        o['town'] = [[len(p), x['kept']] for p, x in zip(ppl, res)]
        json.dump(o, open(os.path.join(D, 'run.json'), 'w'), ensure_ascii=False)
        print('kept', o['kept'], [GOALS[g][0] for g in o['kept_g']], 'drops', sorted((d, GOALS[g][0]) for g, d in o['drop_day'].items()))
        print('habit', {GOALS[g][0]: d for g, d in o['habit_day'].items()}, 'done', o['done'])
