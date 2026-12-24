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
    y = lambda k: st_[min(k, m-2, len(st_)-1)]
    epi = [e for e in s.events if e['kind']=='epidemic' and e['year'] < m]
    epW = sum(e['deaths'] for e in epi if e['side']=='W'); epE = sum(e['deaths'] for e in epi if e['side']=='E')
    invW = [e['year'] for e in s.events if e['kind']=='invention' and e.get('side')=='W' and e['year']<m]
    invE = [e['year'] for e in s.events if e['kind']=='invention' and e.get('side')=='E' and e['year']<m]
    gz, ex = s.lineage()
    return dict(seed=seed, merge=m, contact=s.contact, mixed=s.first.get('mixed_marriage'), w30=y(29)['popW'], e30=y(29)['popE'], wpre=y(m-2)['popW'], epre=y(m-2)['popE'],
                epW=epW, epE=epE, nepi=len(epi)//2 if epi else 0, invW=len(invW), invE=len(invE), share=ex/max(1,gz+ex), final=st_[-1]['pop'],
                ext=s.first.get('extinct'), extt=[e['text'] for e in s.events if 'không còn ai' in e['text']], conflict=s.first.get('conflict'), birthW=s.first.get('birth_W'), birthE=s.first.get('birth_E'))
if __name__ == '__main__':
    with Pool(4) as p: R = p.map(one, range(1, 61))
    json.dump(R, open(sys.argv[1] if len(sys.argv)>1 else 'quick.json', 'w'), ensure_ascii=False)
    md = lambda k, f=lambda r: True: st.median([r[k] for r in R if f(r) and r[k] is not None] or [0])
    print('merge n', sum(r['merge']<1000 for r in R), 'median', md('merge'), 'contact med', md('contact'))
    print('y30 W/E med', md('w30'), md('e30'), 'E>W y30', sum(r['e30']>r['w30'] for r in R))
    print('pre-merge W/E med', md('wpre'), md('epre'), 'E>W pre', sum(r['epre']>r['wpre'] for r in R))
    print('epi deaths W/E total', sum(r['epW'] for r in R), sum(r['epE'] for r in R))
    print('inventions pre-merge W/E med', md('invW'), md('invE'), 'W>E', sum(r['invW']>r['invE'] for r in R))
    print('extrovert share median', md('share'), 'majority', sum(r['share']>0.5 for r in R))
    print('extinct', [ (r['seed'], r['extt']) for r in R if r['extt']])
    print('final med', md('final'), 'first birth W/E', md('birthW'), md('birthE'))
