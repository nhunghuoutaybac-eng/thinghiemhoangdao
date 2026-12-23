"""Thống kê thêm cho 60 seed tập 3: dân số hai làng trước hợp nhất, nạn đói từng bờ, kho dự trữ."""
import sys, os, json, statistics as st
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'sim'))
import sim
from multiprocessing import Pool
CFG = sim.load_config(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'config.json'))
sim.GROUPS.clear(); sim.GROUPS.update(CFG['groups'])
def one(seed):
    s = sim.Island(seed).run()
    m = s.first.get('merge', 1000)
    st_ = s.stats
    y50 = st_[min(49, m - 2)]
    famW = sum(1 for e in s.events if e['kind'] == 'crisis' and e.get('side') == 'W' and e['year'] < m)
    famE = sum(1 for e in s.events if e['kind'] == 'crisis' and e.get('side') == 'E' and e['year'] < m)
    pre = st_[m - 2]
    return dict(seed=seed, merge=m, w50=y50['popW'], e50=y50['popE'], wpre=pre['popW'], epre=pre['popE'],
                famW=famW, famE=famE, fW=s.first.get('famine_W'), fE=s.first.get('famine_E'),
                share=s.lineage()[1] / max(1, sum(s.lineage())), conflict=s.first.get('conflict'),
                storms=sum(1 for e in s.events if e['text'].startswith('Bão') and e['year'] < m))
if __name__ == '__main__':
    with Pool(2) as p: R = p.map(one, range(1, 61))
    json.dump(R, open('batch2.json', 'w'))
    print('E>W at y50:', sum(r['e50'] > r['w50'] for r in R), 'E>W before merge:', sum(r['epre'] > r['wpre'] for r in R))
    print('median w50,e50', st.median([r['w50'] for r in R]), st.median([r['e50'] for r in R]))
    print('first famine W (n,median)', sum(r['fW'] is not None for r in R), st.median([r['fW'] for r in R if r['fW']] or [0]))
    print('first famine E (n,median)', sum(r['fE'] is not None for r in R), st.median([r['fE'] for r in R if r['fE']] or [0]))
    print('famine events pre-merge W/E total', sum(r['famW'] for r in R), sum(r['famE'] for r in R))
    print('spender lineage majority', sum(r['share'] > 0.5 for r in R), 'median', st.median([r['share'] for r in R]))
