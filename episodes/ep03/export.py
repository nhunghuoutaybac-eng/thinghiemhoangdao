"""Chạy seed đã chọn, theo dõi từng cá nhân (sinh, chết, con cái, ghép đôi) và xuất run.json + chars.json."""
import sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sim'))
import sim
cfg = sim.load_config(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.json'))
sim.GROUPS.clear(); sim.GROUPS.update(cfg['groups'])
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 10
born, died, kids, partners, cause = {}, {}, {}, {}, {}
oadd, osnap, odemo, orel, olate = sim.Island.add, sim.Island.snapshot, sim.Island.demography, sim.Island.relations, sim.Island.late_game
def add(self, p):
    born[p.pid] = dict(year=self.year, side=p.side, sex=p.sex, age0=p.age, gz=p.gz)
    if self.year > 0:
        # cha mẹ: người phụ nữ cùng bờ vừa sinh -> tìm qua partner đã ghép
        pass
    oadd(self, p)
def snapshot(self, d):
    for p in self.people:
        if p.partner >= 0:
            partners.setdefault(p.pid, [])
            if p.partner not in partners[p.pid]:
                partners[p.pid].append(p.partner)
        if not p.alive and p.pid not in died:
            died[p.pid] = dict(year=self.year, age=p.age, cause=self._cause.get(p.pid, 'tuổi già/bệnh/đói'))
    osnap(self, d)
def relations(self):
    before = {p.pid for p in self.people if p.alive}
    orel(self)
    for p in self.people:
        if p.pid in before and not p.alive: self._cause[p.pid] = 'xung đột'
def late(self):
    before = {p.pid for p in self.people if p.alive}
    olate(self)
    for p in self.people:
        if p.pid in before and not p.alive: self._cause[p.pid] = 'rời đảo' if getattr(p, 'emigrated', False) else 'nội chiến'
sim.Island.add, sim.Island.snapshot, sim.Island.relations, sim.Island.late_game = add, snapshot, relations, late
# con cái: P mới được tạo trong demography với gz=(f.gz+m.gz)/2 -> ghi cha mẹ bằng cách bọc P
OP = sim.P
cur = {}
def demography(self, s, ratio, cult, disaster):
    n0 = self.nid
    odemo(self, s, ratio, cult, disaster)
sim.Island.demography = demography
isl = sim.Island.__new__(sim.Island)
isl._cause = {}
# ghi cha mẹ: vá vòng lặp sinh bằng cách theo dõi partner của mẹ tại thời điểm sinh
import random
orig_add = sim.Island.add
def add2(self, p):
    add(self, p)
    if self.year > 0:
        # mẹ: phụ nữ có partner cùng side, có thể xác định qua self._mom do demography đặt
        m = getattr(self, '_mom', None)
sim.Island.add = add
# cách đơn giản và chính xác: bọc P() trong module để bắt (mẹ, cha) qua frame locals
import inspect
class PT(OP):
    pass
def mkP(*a, **k):
    p = OP(*a, **k)
    fr = inspect.currentframe().f_back
    if 'f' in fr.f_locals and 'm' in fr.f_locals and fr.f_code.co_name == 'demography':
        f, m = fr.f_locals['f'], fr.f_locals['m']
        kids.setdefault(f.pid, []).append(p.pid); kids.setdefault(m.pid, []).append(p.pid)
        born_par[p.pid] = (f.pid, m.pid)
    return p
born_par = {}
sim.P = mkP
I = sim.Island.__new__(sim.Island); I._cause = {}
sim.Island.__init__(I, SEED, groups=cfg['groups'], n_each=cfg.get('n_each', 100))
I.run()
for p in I.people:
    if p.pid not in died: pass
json.dump(dict(events=I.events, stats=I.stats, first=I.first), open('run.json', 'w'), ensure_ascii=False)
def desc(pid):
    b = born[pid]; d = died.get(pid)
    k = kids.get(pid, [])
    gk = sum(len(kids.get(c, [])) for c in k)
    return dict(pid=pid, **b, died=d, kids=len(k), grandkids=gk, partners=partners.get(pid, []), parents=born_par.get(pid))
out = {}
# người tiền sử lớn tuổi nhất, người hiện đại lớn tuổi nhất
ts = [pid for pid, b in born.items() if b['year'] == 0 and b['gz'] == 1.0]
hd = [pid for pid, b in born.items() if b['year'] == 0 and b['gz'] == 0.0]
out['ts_oldest'] = desc(max(ts, key=lambda x: born[x]['age0']))
out['hd_oldest'] = desc(max(hd, key=lambda x: born[x]['age0']))
out['ts_most_kids'] = desc(max(ts, key=lambda x: (len(kids.get(x, [])), -x)))
out['hd_most_kids'] = desc(max(hd, key=lambda x: (len(kids.get(x, [])), -x)))
out['ts_longest'] = desc(max(ts, key=lambda x: died.get(x, {'age': 999})['age']))
out['hd_longest'] = desc(max(hd, key=lambda x: died.get(x, {'age': 999})['age']))
fb = sorted([pid for pid, b in born.items() if b['year'] > 0], key=lambda x: x)
out['first_baby_W'] = desc(next(x for x in fb if born[x]['side'] == 'W'))
out['first_baby_E'] = desc(next(x for x in fb if born[x]['side'] == 'E'))
mixed = [pid for pid in fb if 0.05 < born[pid]['gz'] < 0.95]
out['first_mixed_baby'] = desc(mixed[0]) if mixed else None
if mixed:
    f, m = born_par[mixed[0]]
    out['first_mixed_parents'] = [desc(f), desc(m)]
hd_kids = sum(len(kids.get(x, [])) for x in hd); ts_kids = sum(len(kids.get(x, [])) for x in ts)
out['founder_kids'] = dict(ts=ts_kids, hd=hd_kids)
out['deaths_by_cause_founders'] = {g: {} for g in ('ts', 'hd')}
for g, L in (('ts', ts), ('hd', hd)):
    for x in L:
        c = died.get(x, {}).get('cause', 'sống'); out['deaths_by_cause_founders'][g][c] = out['deaths_by_cause_founders'][g].get(c, 0) + 1
json.dump(out, open('chars.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False)[:3000])
