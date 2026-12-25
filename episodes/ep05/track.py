"""Theo dõi từng năm (seed 8, năm 1-62): dân số, mức đủ ăn, kỹ năng thực hành trung bình, số phụ nữ 16-45 mỗi bờ -> track.json"""
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sim'))
import sim
cfg = sim.load_config(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.json'))
sim.GROUPS.clear(); sim.GROUPS.update(cfg['groups'])
s = sim.Island(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
out = []
for y in range(62):
    s.step()
    row = dict(year=s.year)
    for k in ('W', 'E'):
        p = s.alive(k)
        row[k] = dict(pop=len(p), food=round(s.ratio.get(k, 0), 2), practical=round(sum(x.culture['practical'] for x in p) / max(1, len(p)), 2),
                      women=sum(1 for x in p if x.sex == 'F' and 16 <= x.age <= 45), store=round(s.store[k]))
    out.append(row)
json.dump(out, open('track.json', 'w'), ensure_ascii=False)
print(out[0], out[9], out[60])
