"""Thí nghiệm 12: Sẽ ra sao nếu bạn TRÚNG SỐ 10 tỷ?
Mô hình (giả định, công khai trong video), đơn vị: triệu đồng, mỗi bước = 1 tháng, 10 năm (120 tháng):
- Thị trấn 100 người + bạn. Ai cũng có lương tháng (7–20 triệu), tiêu 85–100% lương, tiền tiết kiệm ban đầu 10–300 triệu,
  lãi gửi 0,4%/tháng. Bạn: lương 12, tiêu 10, có 80 triệu. Tháng 1 bạn trúng 10.000 triệu (10 tỷ).
- Ba "lỗ rò":
  1) Chi tiêu leo thang: mức muốn tiêu = 10 + 1,5% tài sản mỗi tháng. Thói quen tăng nhanh (25% khoảng cách mỗi tháng)
     nhưng giảm rất chậm (3% mỗi tháng) – tiêu nhiều thì quen, khó bớt.
     Tháng 2–6: mua nhà (2.500, xác suất 80%) và xe (1.000, 70%; xe mất giá 1,5%/tháng). Hết tiền mặt thì bán nhà (được 85%).
  2) Người biết chuyện hỏi vay: ban đầu chỉ 8 người thân biết. Mỗi tháng, mỗi người biết kể cho mỗi người bạn với xác suất 8%.
     Mỗi người biết chuyện, mỗi tháng có 4% hỏi vay (người thân 6%), số tiền trung vị 60 triệu (người thân 120).
     Bạn đồng ý: người thân 85%, bạn bè 60%, người khác 35%; từ chối nếu số tiền > 30% tiền mặt. Chỉ 25% món vay được trả lại (sau 6–24 tháng).
  3) Cơ hội làm ăn người quen rủ: mỗi tháng xác suất 2% × số người biết chuyện / 10 (tối đa 30%); nếu tiền mặt > 500 bạn góp 10–25%
     tiền mặt với xác suất 60%. Sau 12 tháng: 15% lãi gấp 2,5; 25% hòa vốn; 60% mất trắng.
- Nghỉ việc: khi tiền mặt > 3.000, mỗi tháng 30% bạn nghỉ việc. Tiền mặt < 300 thì đi làm lại (lương 10).
python3 jackpot.py SEED -> run.json ; python3 jackpot.py batch ; python3 jackpot.py variants"""
import random, json, sys, os, math, statistics as st
D = os.path.dirname(os.path.abspath(__file__))
N, MONTHS, PRIZE = 100, 120, 10000.0
RATE = 0.004


def run(seed, full=False, prize=PRIZE, secret=False, rule=False, months=MONTHS):
    r = random.Random(seed)
    P = N + 1
    inc = [12.0] + [r.uniform(7, 20) for _ in range(N)]
    frac = [10 / 12] + [r.uniform(0.85, 1.0) for _ in range(N)]
    cash = [80.0] + [r.uniform(10, 300) for _ in range(N)]
    # mạng bạn bè
    fr = [set() for _ in range(P)]
    for i in range(P):
        while len(fr[i]) < 6:
            j = r.randrange(P)
            if j != i: fr[i].add(j); fr[j].add(i)
    rel = set(r.sample(range(1, P), 8))
    you_fr = fr[0] - rel
    know = set(r.sample(sorted(rel), 2)) if secret else set(rel)
    tell_p = 0.01 if secret else 0.08
    habit = 10.0; working = True; house = 0.0; car = 0.0
    loans = []   # [to, amount, due_month or None]
    invs = []    # [amount, due, pitcher]
    asked = [0] * P; got = [0.0] * P; pitched = [0] * P
    ev = []; H = []; snaps = []
    tot = dict(spend=0.0, lent=0.0, repaid=0.0, inv=0.0, inv_back=0.0, asks=0, gives=0, refused=0, pitches=0, inv_n=0, inv_win=0, inv_lose=0)
    quit_m = back_m = house_m = car_m = sold_m = None
    broke_m = None; peak_spend = (0, 0)
    for m in range(1, months + 1):
        if m == 1:
            cash[0] += prize; ev.append(dict(m=m, t='win', v=prize))
        # lan truyền tin
        if m > 1:
            new = set()
            for k in know:
                for f in fr[k]:
                    if f != 0 and f not in know and r.random() < tell_p: new.add(f)
            know |= new
        # mọi người khác: lương, tiêu, lãi
        for i in range(1, P):
            cash[i] += inc[i] * (1 - frac[i]) + max(cash[i], 0) * RATE
        # bạn: lương
        if working: cash[0] += inc[0] if m < (back_m or 10 ** 9) else 10.0
        if not working and back_m: pass
        cash[0] += max(cash[0], 0) * RATE
        # mua nhà / xe
        if not rule and 2 <= m <= 6:
            if house == 0 and house_m is None and r.random() < 0.8 / 5 * 2 and cash[0] > 3000:
                house = 2500.0; cash[0] -= 2500; house_m = m; ev.append(dict(m=m, t='house', v=2500))
            if car == 0 and car_m is None and r.random() < 0.7 / 5 * 2 and cash[0] > 1500:
                car = 1000.0; cash[0] -= 1000; car_m = m; ev.append(dict(m=m, t='car', v=1000))
        car *= 0.985
        # chi tiêu
        wealth = max(cash[0], 0) + house + car
        if rule:
            want = 10 + max(cash[0], 0) * RATE
            habit = want
        else:
            want = 10 + 0.010 * wealth
            habit = habit + 0.25 * (want - habit) if want > habit else habit - 0.03 * (habit - want)
        sp = habit * r.uniform(0.9, 1.1)
        cap = (inc[0] if working else 0) + max(cash[0], 0)
        if sp > cap:
            sp = max(cap, 8.0); habit = max(sp, 10.0)
        cash[0] -= sp; tot['spend'] += sp
        if sp > peak_spend[1]: peak_spend = (m, round(sp, 1))
        # nghỉ việc / đi làm lại
        if working and not rule and cash[0] > 3000 and r.random() < 0.3:
            working = False; quit_m = m; ev.append(dict(m=m, t='quit'))
        if not working and cash[0] < 300:
            working = True; back_m = m; ev.append(dict(m=m, t='back'))
        # hỏi vay
        for i in sorted(know):
            p = (0.05 if i in rel else 0.03) * 0.6 ** asked[i]
            if r.random() < p:
                amt = round(math.exp(r.gauss(math.log(100 if i in rel else 50), 0.6)), 0)
                tot['asks'] += 1; asked[i] += 1
                acc = 0.85 if i in rel else (0.6 if i in you_fr else 0.35)
                if rule and i not in rel: acc = 0.0
                if amt <= 0.3 * cash[0] and r.random() < acc:
                    cash[0] -= amt; cash[i] += amt; got[i] += amt; tot['lent'] += amt; tot['gives'] += 1
                    due = m + r.randint(6, 24) if r.random() < 0.25 else None
                    loans.append([i, amt, due])
                else:
                    tot['refused'] += 1
        for L in loans:
            if L[2] == m:
                back = min(L[1], max(cash[L[0]], 0)); cash[L[0]] -= back; cash[0] += back; tot['repaid'] += back; L[2] = -1
        # cơ hội làm ăn
        pp = min(0.3, 0.02 * len(know) / 10)
        if r.random() < pp:
            pitcher = r.choice(sorted(know)); tot['pitches'] += 1; pitched[pitcher] += 1
            if cash[0] > 500 and not rule and r.random() < 0.6:
                a = cash[0] * r.uniform(0.10, 0.25); cash[0] -= a; tot['inv'] += a; tot['inv_n'] += 1
                invs.append([a, m + 12, pitcher]); ev.append(dict(m=m, t='invest', v=round(a), who=pitcher))
        for I in invs:
            if I[1] == m:
                u = r.random()
                mult = 2.5 if u < 0.15 else (1.0 if u < 0.40 else 0.0)
                cash[0] += I[0] * mult; tot['inv_back'] += I[0] * mult
                tot['inv_win' if mult > 1 else ('inv_lose' if mult == 0 else 'inv_even')] = tot.get('inv_win' if mult > 1 else ('inv_lose' if mult == 0 else 'inv_even'), 0) + 1
                ev.append(dict(m=m, t='inv_result', v=round(I[0]), mult=mult, who=I[2]))
        # hết tiền mặt: bán nhà
        if cash[0] < 0 and house > 0:
            cash[0] += house * 0.85; ev.append(dict(m=m, t='sell_house', v=round(house * 0.85))); house = 0; sold_m = m
        if cash[0] < 0 and car > 0:
            cash[0] += car * 0.8; ev.append(dict(m=m, t='sell_car', v=round(car * 0.8))); car = 0
        nw = [cash[0] + house + car] + cash[1:]
        if broke_m is None and m > 1 and nw[0] < 80: broke_m = m; ev.append(dict(m=m, t='broke'))
        rank = 1 + sum(x > nw[0] for x in nw)
        H.append(dict(m=m, cash=round(cash[0], 1), house=round(house), car=round(car), nw=round(nw[0], 1), rank=rank, spend=round(sp, 1),
                      habit=round(habit, 1), know=len(know), working=working, lent=round(tot['lent']), inv=round(tot['inv']),
                      inv_back=round(tot['inv_back']), asks=tot['asks'], gives=tot['gives']))
        if full: snaps.append([round(x, 1) for x in nw])
    nw0 = H[-1]['nw']
    order = sorted(range(1, P), key=lambda i: -got[i])
    out = dict(seed=seed, final=nw0, final_rank=H[-1]['rank'], broke_m=broke_m, quit_m=quit_m, back_m=back_m, sold_m=sold_m,
               house_m=house_m, car_m=car_m, peak_spend=peak_spend, know_end=H[-1]['know'], **{k: (round(v) if isinstance(v, float) else v) for k, v in tot.items()},
               top_borrowers=[(i, round(got[i]), asked[i], i in rel) for i in order[:5]],
               top_pitch=sorted(((pitched[i], i) for i in range(P)), reverse=True)[:3],
               rank12=H[11]['rank'], rank36=H[35]['rank'], rank60=H[59]['rank'] if months >= 60 else None,
               nw12=H[11]['nw'], nw36=H[35]['nw'], nw60=H[59]['nw'] if months >= 60 else None,
               richest_other=max(nw[1:]),
               lost1_m=next((h['m'] for h in H if h['rank'] > 1), None), half_m=next((h['m'] for h in H if h['rank'] > 50), None),
               last_m=next((h['m'] for h in H if h['rank'] == 101), None), cash_neg=sum(1 for h in H if h['cash'] < 0))
    if full:
        out['hist'] = H; out['snaps'] = snaps; out['events'] = ev; out['rel'] = sorted(rel); out['inc'] = [round(x, 1) for x in inc]
        out['frac'] = [round(x, 3) for x in frac]; out['got'] = [round(x) for x in got]; out['asked'] = asked; out['pitched'] = pitched
        json.dump(out, open(os.path.join(D, 'run.json'), 'w'), ensure_ascii=False)
    return out


md = st.median


def summary(R, tag=''):
    b = [x['broke_m'] for x in R if x['broke_m']]
    print(tag, 'broke', len(b), 'broke_m med', md(b) if b else None, 'final med', round(md([x['final'] for x in R])),
          'final<80', sum(x['final'] < 80 for x in R), 'final>=10000', sum(x['final'] >= 10000 for x in R),
          'rank med', md([x['final_rank'] for x in R]), 'lent med', md([x['lent'] for x in R]), 'spend med', md([x['spend'] for x in R]),
          'inv med', md([x['inv'] for x in R]), 'invback med', md([x['inv_back'] for x in R]), 'quit', sum(1 for x in R if x['quit_m']),
          'back', sum(1 for x in R if x['back_m']), 'sold', sum(1 for x in R if x['sold_m']), 'know med', md([x['know_end'] for x in R]),
          'asks med', md([x['asks'] for x in R]), 'nw36 med', round(md([x['nw36'] for x in R])), 'nw60 med', round(md([x['nw60'] for x in R])))


if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'batch':
        R = [run(s) for s in range(1, 61)]
        V = {}
        V['secret'] = [run(s, secret=True) for s in range(1, 61)]
        V['rule'] = [run(s, rule=True) for s in range(1, 61)]
        V['prize1000'] = [run(s, prize=1000.0) for s in range(1, 61)]
        V['prize50000'] = [run(s, prize=50000.0) for s in range(1, 61)]
        json.dump(dict(main=R, **V), open(os.path.join(D, 'batch.json'), 'w'), ensure_ascii=False)
        summary(R, 'main')
        for k, v in V.items(): summary(v, k)
        for x in R: print(x['seed'], 'final', round(x['final']), 'rank', x['final_rank'], 'broke', x['broke_m'], 'quit', x['quit_m'], 'back', x['back_m'], 'sold', x['sold_m'], 'lent', x['lent'], 'inv', x['inv'], x['inv_back'], 'spend', x['spend'], 'peak', x['peak_spend'], 'know', x['know_end'])
    else:
        x = run(int(a), full=True); [x.pop(k) for k in ('hist', 'snaps', 'events')]; print(x)
