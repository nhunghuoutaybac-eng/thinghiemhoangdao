"""Thí nghiệm: Sẽ ra sao nếu bạn kể một bí mật cho đúng 1 người?
Mô hình (giả định, công khai trong video):
- Trường 1.000 học sinh, 25 lớp x 40 người. Mỗi người có 6 bạn thân cùng lớp và 2 bạn ở lớp khác (quan hệ hai chiều).
- Ngày 0: "bạn" (người số 0) kể cho đúng 1 bạn thân nhất, dặn "đừng kể ai".
- Ai nghe được: với xác suất KEEP thì giữ kín; còn lại sẽ "ngứa miệng" trong HOT ngày, mỗi ngày kể cho 1 người bạn ngẫu nhiên.
- Mỗi lần kể lại, câu chuyện có xác suất MUT bị thêm thắt/sai lệch (tam sao thất bản).
- "Bạn" không kể thêm cho ai. Ghi lại ngày có người quay lại kể bí mật cho chính bạn.
python3 rumor.py SEED -> run.json ; python3 rumor.py batch -> batch.json ; python3 rumor.py scan -> scan.json"""
import random, json, sys, os, statistics as st
D = os.path.dirname(os.path.abspath(__file__))
N, CLS = 1000, 40
KEEP, HOT, MUT, DAYS = 0.4, 3, 0.10, 60

def network(r):
    fr = [set() for _ in range(N)]
    for i in range(N):
        c = i // CLS
        mates = [j for j in range(c * CLS, c * CLS + CLS) if j != i]
        while len([j for j in fr[i] if j // CLS == c]) < 6:
            j = r.choice(mates); fr[i].add(j); fr[j].add(i)
    for i in range(N):
        while len([j for j in fr[i] if j // CLS != i // CLS]) < 2:
            j = r.randrange(N)
            if j // CLS != i // CLS: fr[i].add(j); fr[j].add(i)
    return [sorted(s) for s in fr]

def run(seed, keep=KEEP, hot=HOT, full=False, k=1, other=False):
    r = random.Random(seed)
    fr = network(r)
    know = {0: (0, 0, 0)}           # người -> (ngày biết, số lần truyền tay, phiên bản: 0 = đúng sự thật)
    best = r.choice([j for j in fr[0] if (j // CLS == 0) != other])
    know[best] = (0, 1, 0)
    tellers = {}                    # người -> số ngày còn ngứa miệng
    if r.random() >= keep: tellers[best] = hot
    kept = 0 if best in tellers else 1
    for extra in [j for j in fr[0] if j != best][:k - 1]:   # kể thêm cho người khác (k > 1)
        know[extra] = (0, 1, 0)
        if r.random() >= keep: tellers[extra] = hot
    daily, back, nver = [], None, 0
    for day in range(1, DAYS + 1):
        new = []
        for p in sorted(tellers):
            q = r.choice(fr[p])
            d0, hops, ver = know[p]
            if r.random() < MUT:
                nver += 1; ver = nver
            if q == 0 and back is None:
                back = dict(day=day, hops=hops + 1, changed=ver != 0)
            if q not in know and q not in [x[0] for x in new]:
                new.append((q, hops + 1, ver))
        for p in list(tellers):
            tellers[p] -= 1
            if tellers[p] <= 0: del tellers[p]
        for q, h, v in new:
            know[q] = (day, h, v)
            if r.random() >= keep: tellers[q] = hot
            else: kept += 1
        n = len(know)
        classes = len({p // CLS for p in know})
        true_share = sum(1 for v in know.values() if v[2] == 0) / n
        daily.append(dict(day=day, know=n, classes=classes, true=round(true_share, 3), tellers=len(tellers)))
    def first(th):
        return next((d['day'] for d in daily if d['know'] >= th), None)
    out = dict(seed=seed, final=daily[-1]['know'], d50=first(50), d100=first(100), d500=first(500), d900=first(900),
               all_classes=next((d['day'] for d in daily if d['classes'] == 25), None), back=back,
               true_final=daily[-1]['true'], versions=nver + 1, max_hops=max(v[1] for v in know.values()),
               best_kept=best not in tellers and kept >= 1 and len(know) == 2, died=daily[-1]['know'] < 100,
               stop_day=next((d['day'] for d in daily if d['tellers'] == 0), None))
    if full:
        out['daily'] = daily
        json.dump(out, open(os.path.join(D, 'run.json'), 'w'), ensure_ascii=False)
    return out

if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'batch':
        R = [run(s) for s in range(1, 61)]
        json.dump(R, open(os.path.join(D, 'batch.json'), 'w'), ensure_ascii=False)
        sp = [r for r in R if not r['died']]
        md = lambda xs: st.median(xs) if xs else None
        print('died(<100)', sum(r['died'] for r in R), 'final med', md([r['final'] for r in R]))
        print('spread runs:', len(sp), 'final med', md([r['final'] for r in sp]), 'min', min(r['final'] for r in sp))
        print('d100', md([r['d100'] for r in sp]), 'd500', md([r['d500'] for r in sp if r['d500']]), 'd900', md([r['d900'] for r in sp if r['d900']]), 'n900', sum(1 for r in sp if r['d900']))
        print('all classes', md([r['all_classes'] for r in sp if r['all_classes']]))
        print('back to you', sum(1 for r in R if r['back']), 'day med', md([r['back']['day'] for r in R if r['back']]), 'hops med', md([r['back']['hops'] for r in R if r['back']]), 'changed', sum(1 for r in R if r['back'] and r['back']['changed']))
        print('true share med', md([r['true_final'] for r in sp]), 'versions med', md([r['versions'] for r in sp]), 'max hops med', md([r['max_hops'] for r in sp]))
        print('died early in first 2', sum(1 for r in R if r['final'] <= 2))
    elif a == 'scan':
        out = []
        for keep in (0.0, 0.2, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9):
            R = [run(s, keep=keep) for s in range(1, 61)]
            out.append(dict(keep=keep, med=st.median([r['final'] for r in R]), spread=sum(r['final'] >= 500 for r in R), died=sum(r['final'] < 100 for r in R)))
            print(out[-1])
        R = [run(s, hot=1) for s in range(1, 61)]
        out.append(dict(hot=1, med=st.median([r['final'] for r in R]), spread=sum(r['final'] >= 500 for r in R), died=sum(r['final'] < 100 for r in R))); print(out[-1])
        for kk, oth in ((2, False), (3, False), (1, True)):
            R = [run(s_, k=kk, other=oth) for s_ in range(1, 61)]
            out.append(dict(k=kk, other=oth, med=st.median([r['final'] for r in R]), spread=sum(r['final'] >= 500 for r in R), over100=sum(r['final'] >= 100 for r in R), d14=st.median([r['d100'] for r in R if r['d100']] or [0]))); print(out[-1])
        json.dump(out, open(os.path.join(D, 'scan.json'), 'w'), ensure_ascii=False)
    else:
        r = run(int(a), full=True); r.pop('daily'); print(r)
