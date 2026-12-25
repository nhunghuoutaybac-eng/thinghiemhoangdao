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
    y = lambda k: st_[min(k, len(st_)-1)]
    invW = [e['year'] for e in s.events if e['kind']=='invention' and e.get('side')=='W' and e['year']<m]
    invE = [e['year'] for e in s.events if e['kind']=='invention' and e.get('side')=='E' and e['year']<m]
    farmE = min([e['year'] for e in s.events if e['kind']=='invention' and e.get('side')=='E' and e.get('key')=='farming'] or [None]) if any(e['kind']=='invention' and e.get('side')=='E' and e.get('key')=='farming' for e in s.events) else None
    fam = [e for e in s.events if 'đói' in e['text'] and e['year']<m]
    famW = sum(1 for e in fam if e.get('side')=='W'); famE = sum(1 for e in fam if e.get('side')=='E')
    minE = min(x['popE'] for x in st_[:min(m,len(st_))]); minW = min(x['popW'] for x in st_[:min(m,len(st_))])
    gz, ex = s.lineage()
    return dict(seed=seed, merge=m, contact=s.contact, mentor=s.first.get('mentor'), mixed=s.first.get('mixed_marriage'),
                w10=y(9)['popW'], e10=y(9)['popE'], w30=y(29)['popW'], e30=y(29)['popE'], w50=y(49)['popW'], e50=y(49)['popE'],
                wpre=y(m-2)['popW'], epre=y(m-2)['popE'], minE=minE, minW=minW,
                invW=len(invW), invE=len(invE), farmE=farmE, famW=famW, famE=famE, share=ex/max(1,gz+ex), final=st_[-1]['pop'],
                extt=[e['text'] for e in s.events if 'không còn ai' in e['text']], conflict=s.first.get('conflict'))
if __name__ == '__main__':
    with Pool(4) as p: R = p.map(one, range(1, 61))
    json.dump(R, open(sys.argv[1] if len(sys.argv)>1 else 'quick.json', 'w'), ensure_ascii=False)
    md = lambda k, f=lambda r: True: st.median([r[k] for r in R if f(r) and r[k] is not None] or [0])
    print('merge n', sum(r['merge']<1000 for r in R), 'median', md('merge'), 'contact med', md('contact'), 'mentor n', sum(r['mentor'] is not None for r in R), md('mentor'))
    for k in ('10','30','50','pre'):
        print('y'+k, 'W/E med', md('w'+k), md('e'+k), 'E>W', sum(r['e'+k]>r['w'+k] for r in R))
    print('minE med', md('minE'), 'minW med', md('minW'))
    print('inventions pre-merge W/E med', md('invW'), md('invE'), 'E>W', sum(r['invE']>r['invW'] for r in R))
    print('office farming self-invented n', sum(r['farmE'] is not None for r in R), md('farmE'))
    print('famine events W/E', sum(r['famW'] for r in R), sum(r['famE'] for r in R))
    print('office share median', md('share'), 'majority', sum(r['share']>0.5 for r in R))
    print('extinct', [(r['seed'], r['extt']) for r in R if r['extt']])
    print('final med', md('final'))
