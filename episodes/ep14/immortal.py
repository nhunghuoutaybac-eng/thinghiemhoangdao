"""Thí nghiệm 14: Sẽ ra sao nếu bạn BẤT TỬ? Thị trấn 100 người thường + bạn (không già, không chết), 500 năm.
Đơn vị tiền: "đồng vàng" (1 đồng vàng = thu nhập 1 năm của người bình thường).
Luật:
 1. Người thường: đi làm từ 20 đến 65 tuổi, thu nhập 1 đồng vàng/năm × hệ số riêng; để dành một phần (5–25%).
    Mỗi năm xác suất mất = 0,0004·e^(0,085·tuổi) (tuổi thọ trung bình ~75). Khi mất: một người con 20–35 tuổi ở lại thị trấn, nhận một nửa tài sản.
 2. Tiền để dành được đầu tư: lãi mỗi năm ngẫu nhiên, trung bình 4% (lệch chuẩn 12%), chung cho cả thị trấn.
    Mỗi năm 2% khả năng khủng hoảng chung: ai cũng mất một nửa. Mỗi người mỗi năm 1% khả năng rủi ro riêng (cháy nhà, làm ăn đổ vỡ, mất trộm): mất 80%.
 3. Bạn: thu nhập như người bình thường (hệ số 1), để dành 15%, làm việc mãi mãi, chịu cùng rủi ro.
 4. Bạn thân: mỗi năm bạn có cơ hội kết thêm bạn thân (tối đa 6 cùng lúc), xác suất 35% × độ mở lòng. Năm 1: kết bạn với Lan (25 tuổi).
    Mỗi lần một người bạn thân qua đời, độ mở lòng giảm còn 80%; mỗi năm hồi lại 0,4 điểm phần trăm (tối đa 100%).
"""
import math, random, json, sys, os

YEARS = 500


def sim(seed, years=YEARS, p=None, track=True):
    p = dict(save=0.15, open_loss=0.8, open_rec=0.004, pfriend=0.35, maxf=6, crisis=0.02, crisis_loss=0.5,
             risk=0.01, risk_loss=0.8, mu=0.04, sd=0.12, split=3, inherit=0.5) | (p or {})
    R = random.Random(seed)
    nid = [0]

    def person(age, wealth=0.0, fam=None, mult=None):
        nid[0] += 1
        return dict(id=nid[0], age=age, w=wealth, mult=mult if mult else math.exp(R.gauss(0, 0.3)),
                    s=R.uniform(0.05, 0.25), fam=fam if fam is not None else nid[0], born=-age, gen=0)

    town = [person(R.randint(20, 60), R.uniform(0, 3)) for _ in range(100)]
    LAN = town[0]; LAN['age'] = 25; LAN['born'] = -25   # người bạn đầu tiên (nhân vật theo dõi)
    lan_fam = LAN['fam']
    you = dict(w=1.0)
    friends = {}   # id -> năm kết bạn
    opn = 1.0
    ev = []; yrs = []
    zero_years = 0; min_rank_after = 0; lan_death = None; lanfam_friends = 0
    lost_friends = 0; friend_total = 0; first_zero = None; had_friend = False
    wipes = 0; peak_w = you['w']; richest_years = 0; first_richest = None; last_richest = None
    crises = []; risks = []
    for y in range(1, years + 1):
        r = R.gauss(p['mu'], p['sd'])
        crisis = R.random() < p['crisis']
        if crisis: crises.append(y)
        # bạn
        pre = you['w']
        you['w'] = you['w'] * (1 + r) + p['save'] * 1.0
        if crisis: you['w'] *= (1 - p['crisis_loss'])
        hit = False
        if p.get('spread'):   # chia tài sản ra nhiều nơi: rủi ro riêng chỉ mất 80% của 1/n
            for _ in range(p['spread']):
                if R.random() < p['risk']: you['w'] -= you['w'] * p['risk_loss'] / p['spread']; hit = True
        elif R.random() < p['risk']:
            you['w'] *= (1 - p['risk_loss']); hit = True
        if hit:
            risks.append(y)
            if track: ev.append(dict(y=y, k='risk', before=round(pre, 2), after=round(you['w'], 2)))
        if you['w'] < 0.2 * peak_w and peak_w > 5:
            wipes += 1; peak_w = you['w']
            if track: ev.append(dict(y=y, k='wipe', w=round(you['w'], 2)))
        peak_w = max(peak_w, you['w'])
        # người thường
        dead = []
        for q in town:
            q['age'] += 1
            inc = q['mult'] if 20 <= q['age'] <= 65 else 0.0
            q['w'] = q['w'] * (1 + r + R.gauss(0, 0.03)) + q['s'] * inc
            if crisis: q['w'] *= (1 - p['crisis_loss'])
            if R.random() < p['risk']: q['w'] *= (1 - p['risk_loss'])
            q['w'] = max(q['w'], 0.0)
            if R.random() < min(1, 0.0004 * math.exp(0.085 * q['age'])): dead.append(q)
        for q in dead:
            town.remove(q)
            kid = person(R.randint(20, 35), q['w'] * p['inherit'], q['fam'], q['mult'] * math.exp(R.gauss(0, 0.2)))
            kid['born'] = y - kid['age']; kid['parent'] = q['id']; kid['gen'] = q['gen'] + 1
            town.append(kid)
            if q['id'] in friends:
                lost_friends += 1; opn *= p['open_loss']
                if track: ev.append(dict(y=y, k='friend_dies', id=q['id'], age=q['age'], since=friends[q['id']], open=round(opn, 3),
                                         lan=q['id'] == LAN['id']))
                if q['id'] == LAN['id']: lan_death = y
                del friends[q['id']]
        # kết bạn
        opn = min(1.0, opn + p['open_rec'])
        if y == 1 or (len(friends) < p['maxf'] and R.random() < p['pfriend'] * opn):
            cand = [q for q in town if q['id'] not in friends and q['age'] < 70]
            if y == 1: q = LAN
            else: q = R.choice(cand)
            friends[q['id']] = y; friend_total += 1; had_friend = True
            if q['fam'] == lan_fam and q['id'] != LAN['id']: lanfam_friends += 1
            if track: ev.append(dict(y=y, k='friend', id=q['id'], age=q['age'], lanfam=q['fam'] == lan_fam, gen=q['gen'], open=round(opn, 3)))
        if had_friend and not friends and first_zero is None:
            first_zero = y
        if not friends: zero_years += 1
        ws = sorted([q['w'] for q in town] + [you['w']], reverse=True)
        rank = ws.index(you['w']) + 1
        if rank == 1:
            richest_years += 1; last_richest = y
            if first_richest is None: first_richest = y
        if first_richest: min_rank_after = max(min_rank_after, rank)
        if track:
            fam_w = sum(q['w'] for q in town if q['fam'] == lan_fam)
            yrs.append(dict(y=y, w=round(you['w'], 3), rank=rank, top=round(ws[0], 3), med=round(ws[50], 3), nf=len(friends),
                            open=round(opn, 3), r=round(r, 4), crisis=crisis, fam_w=round(fam_w, 3)))
    out = dict(seed=seed, w=you['w'], rank=rank, wipes=wipes, richest_years=richest_years, first_richest=first_richest,
               last_richest=last_richest, lost_friends=lost_friends, friend_total=friend_total, first_zero=first_zero,
               nf_end=len(friends), open_end=opn, zero_years=zero_years, worst_after=min_rank_after, lan_death=lan_death, lanfam_friends=lanfam_friends, crises=len(crises), risks=len(risks))
    if track:
        out |= dict(years=yrs, events=ev, crisis_years=crises, risk_years=risks, lan_id=LAN['id'])
    return out


if __name__ == "__main__":
    s = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    o = sim(s)
    print({k: v for k, v in o.items() if k not in ('years', 'events')})
