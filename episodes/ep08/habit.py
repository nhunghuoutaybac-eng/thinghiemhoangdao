"""Thí nghiệm 08: Sẽ ra sao nếu mỗi ngày bạn giỏi hơn 1%?
Mô hình (giả định, công khai trong video):
- Thị trấn 1.000 người. Trình độ ban đầu khác nhau (bạn đứng đúng giữa: 100 điểm). 999 người còn lại sống bình thường, trình độ giữ nguyên.
- Bạn và Linh (người bạn cùng bắt đầu, trình độ 100) cùng thử thách: ngày tập +1%, ngày nghỉ -1% (mất dần phần đã tập,
  nhưng không tụt dưới mức ban đầu).
- Có tập hay không phụ thuộc "động lực" m (xác suất tập trong ngày): bắt đầu 0,95; mỗi ngày tập m -0,004 (hết hứng thú dần);
  tròn 7 ngày liên tiếp m +0,03; mỗi lần trình độ cao thêm 10% so với mốc trước m +0,08; nghỉ vì lười m -0,03, nghỉ 2 ngày liền thêm -0,05.
  Mỗi ngày 1/40 khả năng có việc bận/ốm, phải nghỉ 1–4 ngày (không trừ động lực). m < 0,2 = bỏ cuộc hẳn.
python3 habit.py SEED -> run.json ; python3 habit.py batch -> batch.json ; python3 habit.py scan -> scan.json"""
import random, json, sys, os, math, statistics as st
D = os.path.dirname(os.path.abspath(__file__))
N, DAYS = 1000, 365

def town(r):
    others = sorted(100 * math.exp(r.gauss(0, 0.2)) for _ in range(N - 1))
    return others

def person(r, fixed=None, nomiss2=False):
    s, base, m = 100.0, 100.0, 0.95
    streak, skips, busy, best_ms = 0, 0, 0, 100.0
    quit_day, hist, practiced, longest = None, [], 0, 0
    for day in range(1, DAYS + 1):
        if busy == 0 and r.random() < 1 / 40:
            busy = r.randint(1, 4)
        if busy > 0:
            busy -= 1; do = False; forced = True
        else:
            forced = False
            if quit_day is not None: do = False
            elif fixed is not None: do = r.random() < fixed
            elif nomiss2 and skips >= 1: do = True
            else: do = r.random() < m
        if do:
            s *= 1.01; practiced += 1; streak += 1; skips = 0; longest = max(longest, streak)
            if fixed is None:
                m -= 0.004
                if streak % 7 == 0: m += 0.03
                if s >= best_ms * 1.10: best_ms = s; m += 0.08
        else:
            s = max(base, s * 0.99); streak = 0
            if not forced:
                skips += 1
                if fixed is None and quit_day is None:
                    m -= 0.03
                    if skips >= 2: m -= 0.05
        m = min(0.98, max(0.0, m))
        if fixed is None and quit_day is None and m < 0.2: quit_day = day
        hist.append(dict(day=day, s=round(s, 2), m=round(m, 3), do=do, forced=forced))
    return dict(final=s, practiced=practiced, quit=quit_day, longest=longest, hist=hist)

def rank_of(s, others):
    return 1 + sum(1 for o in others if o > s)

def run(seed, full=False, fixed=None, nomiss2=False):
    r = random.Random(seed)
    others = town(r)
    you = person(r, fixed, nomiss2)
    linh = person(r, fixed, nomiss2)
    top = others[-1]
    for h in you['hist']: h['rank'] = rank_of(h['s'], others)
    first_top = next((h['day'] for h in you['hist'] if h['s'] > top), None)
    peak = max(you['hist'], key=lambda h: h['s'])
    out = dict(seed=seed, final=round(you['final'], 2), mult=round(you['final'] / 100, 2), practiced=you['practiced'],
               quit=you['quit'], longest=you['longest'], top=round(top, 1), start_rank=rank_of(100.0, others),
               final_rank=you['hist'][-1]['rank'], best_rank=min(h['rank'] for h in you['hist']), first_top=first_top,
               peak=peak['s'], peak_day=peak['day'],
               linh_final=round(linh['final'], 2), linh_quit=linh['quit'], linh_practiced=linh['practiced'])
    if full:
        out['you'] = you['hist']; out['linh'] = linh['hist']
        out['top10'] = [round(x, 1) for x in others[-10:]]
        json.dump(out, open(os.path.join(D, 'run.json'), 'w'), ensure_ascii=False)
    return out

md = st.median
if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'batch':
        R = [run(s) for s in range(1, 61)]
        json.dump(R, open(os.path.join(D, 'batch.json'), 'w'), ensure_ascii=False)
        print('mult med', md([r['mult'] for r in R]), 'min', min(r['mult'] for r in R), 'max', max(r['mult'] for r in R))
        print('practiced med', md([r['practiced'] for r in R]))
        print('quit', sum(1 for r in R if r['quit']), 'quit day med', md([r['quit'] for r in R if r['quit']] or [0]))
        print('reach top1 ever', sum(1 for r in R if r['first_top']), 'day med', md([r['first_top'] for r in R if r['first_top']] or [0]))
        print('top1 at end', sum(1 for r in R if r['final_rank'] == 1))
        print('final rank med', md([r['final_rank'] for r in R]), 'top10 end', sum(1 for r in R if r['final_rank'] <= 10), 'top100 end', sum(1 for r in R if r['final_rank'] <= 100))
        print('end at <=1.05x', sum(1 for r in R if r['mult'] <= 1.05))
        print('linh quit', sum(1 for r in R if r['linh_quit']))
        for r in R: print(r['seed'], r['mult'], r['practiced'], r['quit'], r['first_top'], r['final_rank'], r['peak'], r['peak_day'], '| linh', r['linh_final'], r['linh_quit'])
    elif a == 'scan':
        out = []
        for p in (1.0, 0.9, 0.8, 0.7, 0.6, 0.5):
            R = [run(s, fixed=p) for s in range(1, 61)]
            out.append(dict(fixed=p, mult=md([r['mult'] for r in R]), top1=sum(1 for r in R if r['final_rank'] == 1), practiced=md([r['practiced'] for r in R]))); print(out[-1])
        R = [run(s, nomiss2=True) for s in range(1, 61)]
        out.append(dict(nomiss2=True, mult=md([r['mult'] for r in R]), top1=sum(1 for r in R if r['final_rank'] == 1), quit=sum(1 for r in R if r['quit']), practiced=md([r['practiced'] for r in R]))); print(out[-1])
        json.dump(out, open(os.path.join(D, 'scan.json'), 'w'), ensure_ascii=False)
    else:
        r = run(int(a), full=True); [r.pop(k) for k in ('you', 'linh', 'top10')]; print(r)
