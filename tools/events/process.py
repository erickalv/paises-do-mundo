"""raw_*.json + ents/ -> local events in the app's format (conservative: one clear year, a place, a Portuguese name)"""
import json,glob,os,re,sys
from ents import vals
KIND={'coup':'pol','impeach':'pol','genelec':'pol','preselec':'pol','referendum':'pol','indep':'pol','statute':'pol',
      'battle':'mil','siege':'mil','civilwar':'mil','rebellion':'mil','invasion':'mil',
      'treaty':'dip','peace':'dip',
      'revolution':'soc','protest':'soc','massacre':'soc','genocide':'soc','terror':'soc','assassin':'pol','riot':'soc',
      'quake':'dis','disaster':'dis','pandemic':'dis','volcano':'dis','cyclone':'dis'}
CAPITAL_OK={'pol'}     # events that may be placed at the country's capital when they have no place of their own
def ent(q):
    f=f'ents/{q}.json'
    return json.load(open(f)) if os.path.exists(f) else None
def year_of(e):
    ys=set()
    for p in ('P585','P580'):
        for v,c in vals(e,p):
            if v.get('precision',0)<9: continue
            ys.add(int(v['time'][:v['time'].index('-',1)]))
        if ys: break
    return ys.pop() if len(ys)==1 else None
def coord(e):
    # a coarse point (precision 0.1 degree or worse) stands for a whole region: no place
    cs=[(v['latitude'],v['longitude']) for v,_ in vals(e,'P625') if v.get('globe','').endswith('Q2') and (v.get('precision') or 0) <= 0.05]
    return cs[0] if len(cs)==1 or (cs and max(abs(a-cs[0][0])+abs(b-cs[0][1]) for a,b in cs)<1) else None
def label(e,lang='pt'):
    L=e.get('labels',{})
    for l in ([lang,'pt-br'] if lang=='pt' else [lang]):
        if l in L: return L[l]['value']
def capital(cty):
    c=ent(cty)
    if not c: return None
    caps=[v['id'] for v,cl in vals(c,'P36') if 'id' in v and 'P582' not in cl.get('qualifiers',{})]
    if len(caps)!=1: return None
    ce=ent(caps[0]); return coord(ce) if ce else None
base=json.load(open('base126.json')); have={e['q'] for e in base}
out={}; why={}
order=list(KIND)
files=sorted(glob.glob('raw_*.json'),key=lambda f:order.index(f[4:-5]) if f[4:-5] in order else 99)
for f in files:
    name=f[4:-5]; k=KIND.get(name,'')
    for x in json.load(open(f)):
        q=x['e']['value'].rsplit('/',1)[1]
        if q in out or q in have or q in why: continue
        e=ent(q)
        if not e: why[q]='noent'; continue
        y=year_of(e)
        if y is None: why[q]='year'; continue
        sl=e.get('sitelinks',{})
        pt=sl.get('ptwiki',{}).get('title'); en=sl.get('enwiki',{}).get('title')
        n=(re.sub(r'\s*\([^)]*\)$','',pt) if pt else None) or e.get('labels',{}).get('pt-br',{}).get('value') or label(e)
        if not n: why[q]='nopt'; continue
        if not (pt or en): why[q]='nowiki'; continue
        c=coord(e); pl=None
        if not c:
            locs=[v['id'] for v,_ in vals(e,'P276') if 'id' in v]
            if len(locs)==1 and ent(locs[0]):
                le=ent(locs[0]); pl=label(le)
                # a whole country as the place: its capital, not the middle of the country
                c=capital(locs[0]) if vals(le,'P36') else coord(le)
        ctys=[v['id'] for v,_ in vals(e,'P17') if 'id' in v]
        if len(ctys)==1 and ent(ctys[0]): pl=pl or label(ent(ctys[0]))
        if not c and k in CAPITAL_OK and len(ctys)==1: c=capital(ctys[0])
        if not c: why[q]='noplace'; continue
        p=sum(1 for s in sl if s.endswith('wiki') and s not in('commonswiki','specieswiki','metawiki','wikidatawiki'))
        n=n[0].upper()+n[1:]
        out[q]={'n':n,'y':y,'lat':round(c[0],3),'lon':round(c[1],3),'k':k,'w':('pt:'+pt) if pt else 'en:'+en,'p':p,'q':q,**({'pl':pl} if pl else {})}
from collections import Counter
print('new',len(out),Counter(v['k'] for v in out.values()),'dropped',Counter(why.values()))
json.dump(list(out.values()),open('local.json','w'),ensure_ascii=False,indent=0)
