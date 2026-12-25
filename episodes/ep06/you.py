"""Tập mẫu 'Sẽ ra sao nếu bạn là 1 trong 100 người cuối cùng trên Trái Đất?'
'Bạn' = người đầu tiên ở trại tây có tuổi 22-28 lúc đổ bộ. Theo dõi số phận và dòng máu của 'bạn' qua 1.000 năm.
python3 you.py batch  -> you_batch.json (60 seed);  python3 you.py SEED -> run.json + you.json"""
import sys, os, json, inspect, statistics as st
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sim'))
import sim
D = os.path.dirname(os.path.abspath(__file__))
CFG = sim.load_config(os.path.join(D, 'config.json'))
sim.GROUPS.clear(); sim.GROUPS.update(CFG['groups'])
OP = sim.P
PAR = {}
def mkP(*a, **k):
    p = OP(*a, **k)
    fr = inspect.currentframe().f_back
    if fr.f_code.co_name == 'demography' and 'f' in fr.f_locals and 'm' in fr.f_locals:
        PAR[p.pid] = (fr.f_locals['f'].pid, fr.f_locals['m'].pid)
    return p
sim.P = mkP

def run(seed, full=False):
    PAR.clear()
    I = sim.Island(seed, groups=CFG['groups'], n_each=CFG['n_each'])
    you = next(p for p in I.people if p.side == 'W' and 22 <= p.age <= 28)
    info = dict(pid=you.pid, sex=you.sex, age0=you.age, partner=None)
    frac = {you.pid: 1.0}
    kids, death = [], None
    yearly = []
    I.log("start", f"{CFG['n_each']} người ở trại tây, {CFG['n_each']} người ở trại đông")
    for _ in range(I.years):
        n0 = I.nid
        alive_before = {p.pid: p for p in I.people if p.alive}
        I.step()
        for pid in range(n0 + 1, I.nid + 1):
            if pid in PAR:
                f, m = PAR[pid]
                v = (frac.get(f, 0) + frac.get(m, 0)) / 2
                if v > 0: frac[pid] = v
                if you.pid in (f, m): kids.append((pid, I.year))
        if death is None and not you.alive:
            death = dict(year=I.year, age=you.age)
        if info['partner'] is None and you.partner >= 0:
            info['partner'] = you.partner; info['partner_year'] = I.year
        a = I.alive()
        carriers = [p for p in a if frac.get(p.pid, 0) > 0]
        yearly.append(dict(year=I.year, pop=len(a), carriers=len(carriers), share=round(sum(frac.get(p.pid, 0) for p in a) / max(1, len(a)), 4)))
        if not a:
            break
    kid_ids = {k for k, _ in kids}
    grand = sum(1 for pid, (f, m) in PAR.items() if f in kid_ids or m in kid_ids)
    last = yearly[-1]
    out = dict(seed=seed, you=info, death=death, kids=len(kids), kid_years=[y for _, y in kids], grandkids=grand,
               final_pop=last['pop'], final_carriers=last['carriers'], final_share=last['share'], end_year=last['year'],
               extinct=last['pop'] == 0, merge=I.first.get('merge'), forgot=I.first.get('forgot'),
               peak_carriers=max(y['carriers'] for y in yearly),
               all_carry_year=next((y['year'] for y in yearly if y['pop'] and y['carriers'] == y['pop']), None),
               min_pop=min(y['pop'] for y in yearly[:200]))
    if full:
        json.dump(dict(events=I.events, stats=I.stats, first=I.first), open(os.path.join(D, 'run.json'), 'w'), ensure_ascii=False)
        out['yearly'] = yearly
        json.dump(out, open(os.path.join(D, 'you.json'), 'w'), ensure_ascii=False)
    return out

if __name__ == '__main__':
    if sys.argv[1] == 'batch':
        from multiprocessing import Pool
        with Pool(2) as pl: R = pl.map(run, range(1, 61))
        json.dump(R, open(os.path.join(D, 'you_batch.json'), 'w'), ensure_ascii=False)
        md = lambda xs: st.median(xs) if xs else None
        print('extinct', sum(r['extinct'] for r in R))
        print('you kids>0', sum(r['kids'] > 0 for r in R), 'kids med', md([r['kids'] for r in R]))
        print('bloodline alive y1000', sum(r['final_carriers'] > 0 for r in R), 'everyone carries', sum(r['final_pop'] > 0 and r['final_carriers'] == r['final_pop'] for r in R))
        print('share med (alive)', md([r['final_share'] for r in R if r['final_carriers'] > 0]))
        print('death age med', md([r['death']['age'] for r in R if r['death']]))
        print('all carry year med', md([r['all_carry_year'] for r in R if r['all_carry_year']]))
        print('final pop med', md([r['final_pop'] for r in R]), 'min pop 200y med', md([r['min_pop'] for r in R]))
        print('forgot med', md([r['forgot'] for r in R if r['forgot']]), sum(1 for r in R if r['forgot']))
    else:
        r = run(int(sys.argv[1]), True); r.pop('yearly'); print(r)
