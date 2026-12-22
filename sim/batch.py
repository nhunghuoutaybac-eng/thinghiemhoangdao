import sim, statistics as st, json, sys, os
CFG=sim.load_config(os.environ['CFG']) if os.environ.get('CFG') else {}
if CFG: sim.GROUPS.clear(); sim.GROUPS.update(CFG['groups'])
rows=[]
from multiprocessing import Pool
def one(seed):
    s=sim.Island(seed, groups=CFG.get('groups'), n_each=CFG.get('n_each',100)).run(); return s
def row(seed):
    s=sim.Island(seed, groups=CFG.get('groups'), n_each=CFG.get('n_each',100)).run()
    last=s.stats[-1]
    gz,ex=s.lineage()
    return dict(seed=seed, final=last['pop'], year_end=last['year'], ex_share=ex/max(1,gz+ex),
        ext=s.first.get('extinct'), ext_side=[e['text'] for e in s.events if 'không còn ai sống sót' in e['text'] and 'Làng' in e['text']],
        mixed_mar=s.first.get('mixed_marriage'), merge=s.first.get('merge'), mentor=s.first.get('mentor'),
        contact=s.contact, farming=min([e['year'] for e in s.events if e.get('key')=='farming'] or [None]) if any(e.get('key')=='farming' for e in s.events) else None,
        deforest=s.first.get('deforest_W'), colonies=s.first.get('colony_n',0), civil=s.first.get('civil_n',0),
        peak=max(x['pop'] for x in s.stats), min_early=min(x['pop'] for x in s.stats[:80]))
if __name__=='__main__':
  with Pool(2) as pl: rows=pl.map(row, range(1,61))
  json.dump(rows,open(os.environ.get('OUT','batch.json'),'w'),ensure_ascii=False)
  n=len(rows)
  print('all dead:', sum(r['final']==0 for r in rows))
  print('8x village extinct:', sum(any(sim.GROUPS['8X']['name'] in t for t in r['ext_side']) for r in rows), ' GZ village extinct:', sum(any(sim.GROUPS['GZ']['name'] in t for t in r['ext_side']) for r in rows))
  print('8x lineage >0 at end:', sum(r['ex_share']>0 for r in rows), 'median share among those', st.median([r['ex_share'] for r in rows if r['ex_share']>0] or [0]))
  print('mixed marriage happened:', sum(r['mixed_mar'] is not None for r in rows), 'merge:', sum(r['merge'] is not None for r in rows))
  print('mentor:', sum(r['mentor'] is not None for r in rows), 'median yr', st.median([r['mentor'] for r in rows if r['mentor']] or [0]))
  print('8x extinct year median', st.median([r['ext'] for r in rows if r['ext']] or [0]))
  print('final pop median', st.median([r['final'] for r in rows]), 'min early pop median', st.median([r['min_early'] for r in rows]))
  print('farming median', st.median([r['farming'] for r in rows if r['farming']]))
