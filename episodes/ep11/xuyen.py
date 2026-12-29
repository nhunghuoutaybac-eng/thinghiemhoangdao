"""Thí nghiệm 11: Sẽ ra sao nếu bạn XUYÊN KHÔNG về một ngôi làng cổ với kiến thức hiện đại?
Mô hình giả định (luật chơi nói rõ trong video):
- Làng cổ trên đảo, 100 người. Bạn xuất hiện, biết cách làm 10 thứ hiện đại. Mỗi tháng bạn làm 1 việc.
- Mỗi thứ cần số "tháng công", có thể cần người phụ giúp (chỉ người tin bạn ≥ 0,4 mới giúp), và có tỉ lệ làm thành công
  mỗi lần thử (bạn chỉ nhớ lờ mờ cách làm). Thất bại trước mặt cả làng thì niềm tin giảm.
- Làm xong, dân làng chỉ áp dụng nếu tin bạn: mỗi tháng xác suất áp dụng = 0,08 × niềm tin². Niềm tin tăng khi thấy
  điều "kỳ diệu" (độ ấn tượng) hoặc thấy lợi ích tận mắt (mùa màng, qua được năm mất mùa), và lan qua bạn bè.
- Dân số: sinh, chết theo tuổi; ốm yếu giảm khi đun sôi nước/xà phòng; thiếu ăn làm tăng tử vong, giảm sinh.
- Mùa màng: tốt/thường/mất mùa ngẫu nhiên (luồng ngẫu nhiên riêng, giống hệt ở làng không có bạn).
python3 xuyen.py SEED [strategy] -> run.json ; python3 time.py batch
"""
import random, json, sys, os, statistics as st
D = os.path.dirname(os.path.abspath(__file__))
YEARS = 20

# name, labor-months, min helpers, p success/attempt, retry labor, wow (trust boost), kind, effect
TECH = {
    'nuoc':   dict(name="Đun sôi nước uống", labor=1, helpers=0, p=0.95, retry=1, wow=0.00, kind='habit', sick=0.35),
    'xaphong': dict(name="Xà phòng từ tro và mỡ", labor=4, helpers=0, p=0.4, retry=2, wow=0.03, kind='habit', sick=0.20),
    'phan':   dict(name="Phân ủ", labor=3, helpers=0, p=0.9, retry=1, wow=0.00, kind='farm', food=0.15, delay=6),
    'luan':   dict(name="Luân canh", labor=3, helpers=0, p=0.9, retry=1, wow=0.00, kind='farm', food=0.20, delay=24),
    'kho':    dict(name="Kho lương dự trữ", labor=12, helpers=4, p=0.85, retry=4, wow=0.02, kind='build'),
    'guong':  dict(name="Guồng nước tưới ruộng", labor=30, helpers=8, p=0.5, retry=10, wow=0.15, kind='build', drought=0.2, food=0.10),
    'xe':     dict(name="Xe cút kít", labor=4, helpers=0, p=0.9, retry=1, wow=0.05, kind='farm', food=0.05, delay=0),
    'labàn':  dict(name="La bàn từ kim khâu", labor=2, helpers=0, p=0.6, retry=1, wow=0.22, kind='show'),
    'pin':    dict(name="Pin từ chanh", labor=3, helpers=0, p=0.5, retry=2, wow=0.15, kind='show'),
    'mayin':  dict(name="Máy in", labor=48, helpers=3, p=0.25, retry=12, wow=0.40, kind='show'),
}
STRAT = {
    'huuich': ['nuoc', 'xaphong', 'phan', 'luan', 'kho', 'guong', 'xe', 'labàn', 'pin', 'mayin'],
    'hoanhtrang': ['mayin', 'pin', 'labàn', 'guong', 'xe', 'kho', 'phan', 'luan', 'xaphong', 'nuoc'],
    'xenke': ['labàn', 'nuoc', 'phan', 'pin', 'xaphong', 'kho', 'luan', 'guong', 'xe', 'mayin'],
}


def base_death(age):
    if age < 5: return 0.020, 0.060      # (không do ốm, do ốm) mỗi năm
    if age < 15: return 0.004, 0.008
    if age < 50: return 0.006, 0.006
    if age < 65: return 0.020, 0.012
    return 0.070, 0.030


class P:
    __slots__ = ('id', 'age', 'f', 'alive', 't', 'ad', 'mom', 'fr', 'born', 'died', 'cause', 'name')


def run(seed, strategy='huuich', you=True, full=False, years=YEARS, order=None):
    rd = random.Random(seed * 7 + 1)       # dân số + niềm tin
    rh = random.Random(seed * 13 + 5)      # mùa màng (giống nhau dù có bạn hay không)
    harvest = [rh.choices([1.1, 1.0, 0.7], [0.3, 0.55, 0.15])[0] for _ in range(years + 1)]
    ppl = []
    def new(age, f, mom=None, month=0):
        p = P(); p.id = len(ppl); p.age = age; p.f = f; p.alive = True; p.mom = mom
        p.t = (mom.t * 0.8 if mom else max(0.0, rd.gauss(0.05, 0.03)))
        p.ad = set(mom.ad & {'nuoc', 'xaphong'}) if mom else set()
        p.fr = []; p.born = month; p.died = None; p.cause = None; p.name = None
        ppl.append(p); return p
    for i in range(100):
        new(rd.choice([rd.uniform(0, 15), rd.uniform(15, 45), rd.uniform(15, 45), rd.uniform(45, 75)]), rd.random() < 0.5)
    # nhân vật: bà Tư (người già nhất), bé Cún (đứa trẻ 7–9 tuổi), anh Ba (nông dân 25–35)
    oldest = max(ppl, key=lambda p: p.age); oldest.name = 'BÀ TƯ'; oldest.f = True; oldest.t = 0.0
    kid = min((p for p in ppl if 6 <= p.age <= 10), key=lambda p: abs(p.age - 8), default=None)
    if kid: kid.name = 'CÚN'; kid.t = 0.30
    ba = min((p for p in ppl if 24 <= p.age <= 36 and not p.f), key=lambda p: abs(p.age - 30), default=None)
    if ba: ba.name = 'ANH BA'
    for p in ppl:
        p.fr = rd.sample(range(100), 5)
    queue = list(order or STRAT[strategy]) if you else []
    done, failed, events = [], {}, []
    cur, prog = None, 0.0
    store = 0.0
    hist = []
    adopt_month = {}
    deaths_year = dict(child=0, all=0, hunger=0)
    ylog = []
    snaps = []; cad = {}
    for m in range(1, years * 12 + 1):
        alive = [p for p in ppl if p.alive]
        mt = st.mean(p.t for p in alive)
        trusted = sum(p.t >= 0.4 for p in alive if p.age >= 14)
        # --- bạn làm việc ---
        if you and (cur or queue):
            if cur is None:
                # chọn việc đầu tiên trong danh sách đủ người phụ
                for k in queue:
                    if TECH[k]['helpers'] <= trusted:
                        cur = k; queue.remove(k); prog = 0.0
                        events.append(dict(m=m, ev='start', k=k, trusted=trusted, mt=round(mt, 3))); break
                else:
                    if m % 12 == 1: events.append(dict(m=m, ev='stuck', k=queue[0], trusted=trusted, need=TECH[queue[0]]['helpers']))
            if cur:
                T = TECH[cur]
                prog += 1.0 + 0.25 * min(trusted, max(T['helpers'] * 2, 2))
                if prog >= T['labor']:
                    if rd.random() < T['p']:
                        done.append(cur); adopt_month[cur] = m
                        boost = T['wow']
                        for p in alive:
                            p.t = min(1.0, p.t + boost * (1 - p.t) * rd.uniform(0.5, 1.5))
                        events.append(dict(m=m, ev='done', k=cur, mt_before=round(mt, 3))); cur = None
                    else:
                        failed[cur] = failed.get(cur, 0) + 1
                        pen = 0.02 + 0.08 * T['wow']
                        for p in alive:
                            p.t = max(0.0, p.t - pen * rd.uniform(0.5, 1.5))
                        events.append(dict(m=m, ev='fail', k=cur, n=failed[cur]))
                        prog = T['labor'] - T['retry']
        # --- áp dụng / bỏ ---
        for p in alive:
            if p.age < 14: continue
            for k in done:
                if TECH[k]['kind'] in ('habit', 'farm') and k not in p.ad:
                    if rd.random() < 0.08 * p.t * p.t:
                        p.ad.add(k)
                elif k in p.ad and rd.random() < 0.01 * (1 - p.t):
                    p.ad.discard(k)
        for p in alive:  # trẻ em theo mẹ
            if p.age < 14 and p.mom is not None and p.mom.alive:
                p.ad = set(x for x in p.mom.ad if x in ('nuoc', 'xaphong'))
        # --- niềm tin lan qua bạn bè ---
        tv = {p.id: p.t for p in ppl}
        for p in alive:
            fr = [tv[j] for j in p.fr if ppl[j].alive]
            if fr: p.t += 0.04 * (st.mean(fr) - p.t)
        # --- sinh/chết hằng tháng ---
        adults = [p for p in alive if p.age >= 14]
        farmers = [p for p in alive if 14 <= p.age < 62]
        def frac(k):
            return sum(1 for p in farmers if k in p.ad) / max(1, len(farmers))
        mult = 1.0
        for k in ('phan', 'luan', 'xe'):
            if k in done and m - adopt_month[k] >= TECH[k]['delay']:
                mult += TECH[k]['food'] * frac(k)
        if 'guong' in done: mult += TECH['guong']['food']
        y = (m - 1) // 12
        hv = harvest[y]
        if hv < 1 and 'guong' in done: hv = min(1.0, hv + TECH['guong']['drought'])
        prod = len(farmers) * 1.45 * mult * hv
        need = sum(1.0 if p.age >= 14 else 0.6 for p in alive)
        ratio = prod / need
        if 'kho' in done:
            if ratio > 1: store = min(0.4 * need, store + (ratio - 1) * need / 12)
            elif ratio < 1 and store > 0:
                use = min(store, (1 - ratio) * need / 12 * 12)
                store -= use / 12; ratio = min(1.0, ratio + use / need)
        food = min(1.2, ratio)
        for p in list(alive):
            nd, sk = base_death(p.age)
            sick = sk * (1 - (TECH['nuoc']['sick'] if 'nuoc' in p.ad else 0)) * (1 - (TECH['xaphong']['sick'] if 'xaphong' in p.ad else 0))
            hung = max(0.0, 1 - food) * (0.5 if p.age < 5 or p.age >= 60 else 0.25)
            q = (nd + sick + hung) / 12
            if rd.random() < q:
                p.alive = False; p.died = m
                r_ = rd.random() * (nd + sick + hung)
                p.cause = 'old' if r_ < nd else ('sick' if r_ < nd + sick else 'hunger')
                deaths_year['all'] += 1; deaths_year['child'] += p.age < 5; deaths_year['hunger'] += p.cause == 'hunger'
                continue
            if p.f and 18 <= p.age <= 40 and rd.random() < 0.22 * min(1.0, food) ** 2 / 12:
                b = new(0.0, rd.random() < 0.5, p, m); b.fr = rd.sample([q_.id for q_ in alive], min(5, len(alive)))
        for p in ppl:
            if p.alive: p.age += 1 / 12
        # --- hằng năm: niềm tin vì lợi ích tận mắt ---
        if m % 12 == 0:
            alive = [p for p in ppl if p.alive]
            base_ratio = len(farmers) * 1.45 * harvest[y] / need
            gain = ratio - base_ratio
            saw = harvest[y] < 1 and ('kho' in done or 'guong' in done) and ratio > base_ratio + 0.1
            for p in alive:
                if gain > 0.03: p.t = min(1.0, p.t + 0.3 * gain * (1 - p.t) * (1.0 if p.ad & {'phan', 'luan', 'xe'} else 0.5))
                if saw: p.t = min(1.0, p.t + 0.2 * (1 - p.t))
                if 'nuoc' in p.ad: p.t = min(1.0, p.t + 0.005)
            ylog.append(dict(year=y + 1, pop=len(alive), harvest=harvest[y], food=round(ratio, 3), base_food=round(base_ratio, 3),
                             mt=round(st.mean(p.t for p in alive), 3), trusted=sum(p.t >= 0.4 for p in alive if p.age >= 14),
                             adopt={k: round(sum(1 for p in alive if p.age >= 14 and k in p.ad) / max(1, sum(1 for p in alive if p.age >= 14)), 3) for k in done if TECH[k]['kind'] != 'show'},
                             deaths=deaths_year['all'], child_deaths=deaths_year['child'], hunger_deaths=deaths_year['hunger'],
                             births=sum(1 for p in ppl if p.born and (m - 12) < p.born <= m), done=list(done), saved=saw))
            deaths_year = dict(child=0, all=0, hunger=0)
        if full:
            alive = [p for p in ppl if p.alive]
            for p in ppl:
                if p.name:
                    for k in p.ad:
                        cad.setdefault(p.name, {}).setdefault(k, m)
            if m % 6 == 0 or m <= 3:
                snaps.append(dict(m=m, p=[[round(p.t, 2), len(p.ad & {'nuoc', 'xaphong', 'phan', 'luan', 'xe'}), p.name or ''] for p in ppl if p.alive]))
            hist.append(dict(m=m, pop=len(alive), mt=round(st.mean(p.t for p in alive), 3)))
    alive = [p for p in ppl if p.alive]
    out = dict(seed=seed, strategy=strategy if you else 'none', pop=len(alive), done=done, failed=failed,
               ylog=ylog, mt=round(st.mean(p.t for p in alive), 3),
               child_deaths=sum(y['child_deaths'] for y in ylog), hunger_deaths=sum(y['hunger_deaths'] for y in ylog),
               deaths=sum(y['deaths'] for y in ylog), births=sum(y['births'] for y in ylog), harvest=harvest[:years])
    if full:
        out['events'] = events; out['hist'] = hist
        out['chars'] = [dict(name=p.name, age0=round(p.age - (p.died or years * 12) / 12 + p.born / 12, 1) if p.born == 0 else None,
                             alive=p.alive, died=p.died, cause=p.cause, t=round(p.t, 3), ad=sorted(p.ad)) for p in ppl if p.name]
        out['snaps'] = snaps; out['cad'] = cad
    return out


md = st.median
def summ(R, tag):
    print(tag, 'pop med', md([r['pop'] for r in R]), 'child', md([r['child_deaths'] for r in R]), 'hunger', md([r['hunger_deaths'] for r in R]),
          'ndone', md([len(r['done']) for r in R]), 'mt', md([r['mt'] for r in R]))

if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'batch':
        out = {}
        for s in ['none', 'huuich', 'hoanhtrang', 'xenke']:
            R = [run(sd, s if s != 'none' else 'huuich', you=s != 'none') for sd in range(1, 61)]
            summ(R, s); out[s] = R
        json.dump(out, open(os.path.join(D, 'batch.json'), 'w'), ensure_ascii=False)
    else:
        sd = int(a); stg = sys.argv[2] if len(sys.argv) > 2 else 'huuich'
        x = run(sd, stg, full=True); b = run(sd, stg, you=False)
        print('pop', x['pop'], 'base', b['pop'], 'done', x['done'], 'failed', x['failed'], 'child', x['child_deaths'], b['child_deaths'], 'hunger', x['hunger_deaths'], b['hunger_deaths'])
        for e in x['events']: print(e)
        for yl in x['ylog']: print(yl)
        print(x['chars'])
