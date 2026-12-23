"""Ghi kho dự trữ, tỉ lệ lương thực và mức 'ăn tiêu' từng bờ theo năm cho seed được chọn -> store.json."""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sim'))
import sim
cfg = sim.load_config(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.json'))
sim.GROUPS.clear(); sim.GROUPS.update(cfg['groups'])
SEED = int(sys.argv[1]); rows = []
o = sim.Island.snapshot
def snap(self, d):
    rows.append(dict(year=self.year, storeW=round(self.store['W'], 1), storeE=round(self.store['E'], 1),
                     ratioW=round(self.ratio.get('W', 0), 3), ratioE=round(self.ratio.get('E', 0), 3),
                     feastW=round(self.feast['W'], 3), feastE=round(self.feast['E'], 3), dis=d.get('name', '')))
    o(self, d)
sim.Island.snapshot = snap
sim.Island(SEED).run()
json.dump(rows, open('store.json', 'w'))
for r in rows[:90]: print(r)
