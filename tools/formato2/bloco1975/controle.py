"""Pontos de controle (cidade, facção) dos mapas de guerra da Wikipedia em 31/dez de cada ano -> controle.json"""
import re,json,collections,sys
from wiki import rev
M={'siria':(['Module:Syrian Civil War detailed map'],2013,2026),'iraque':(['Module:Iraqi insurgency detailed map'],2014,2019),'ucrania':(['Module:Russo-Ukrainian war detailed map'],2014,2026),
 'libia':(['Module:Libyan Civil War detailed map'],2014,2026),'iemen':(['Module:Yemeni Civil War detailed map'],2014,2026),'somalia':(['Module:Somali Civil War detailed map'],2013,2026),
 'sudao':(['Module:Sudanese Internal Conflict detailed map'],2012,2026),'mali':(['Module:Mali War detailed map'],2012,2026),'mianmar':(['Module:Myanmar Civil War detailed map'],2018,2026),
 'nigeria':(['Module:Nigerian insurgency detailed map'],2014,2026),'rca':(['Module:Central African Republic Civil War detailed map'],2013,2026),'etiopia':(['Module:Ethiopian wars and insurgencies detailed map'],2019,2026),'artsakh':(['Module:Nagorno-Karabakh conflict detailed map'],2015,2024),
 'gaza':(['Module:Israeli-Palestinian conflict detailed map'],2014,2026),'libano':(['Module:South Lebanon detailed map'],2023,2026)}
def pts(t):
    out=[]
    if 'location map~' in t.lower():   # até 2013 os pontos ficavam em predefinições {{location map~ |lat=..|long=..}}
        for m in re.finditer(r'\{\{location map~(.*?)\}\}',t,re.S|re.I):
            g=lambda k:(re.search(r'\|\s*'+k+r'\s*=\s*([^|\n}]*)',m[1]) or [None,''])[1].strip()
            try: out.append((float(g('lat')),float(g('long')),g('mark'),0,g('link').strip('#')))
            except ValueError: pass
        return out
    for m in re.finditer(r'\{([^{}]*?\blat\s*=[^{}]*)\}',t):
        s=m[1]; g=lambda k:(re.search(r'\b'+k+r'\s*=\s*"?([^",}]*)"?',s) or [None,''])[1].strip()
        try: out.append((float(g('lat')),float(g('long') or g('lon')),g('mark'),float(re.sub(r'[^\d.]','',g('marksize')) or 0),g('label') or g('link')))
        except ValueError: pass
    return out
if __name__=='__main__':
    R={}
    for k,(ts,a,b) in M.items():
        for y in range(a,b+1):
            P=[]; ids=[]
            for t in ts:
                r=rev(t,f'{y}-12-31')
                if r: P+=pts(r[2]); ids.append((t,r[0],r[1][:10]))
            R[f'{k} {y}']=dict(p=P,rev=ids); print(k,y,ids and ids[0][1:],len(P),collections.Counter(p[2] for p in P).most_common(7),flush=True)
    json.dump(R,open('controle.json','w'),ensure_ascii=False)
