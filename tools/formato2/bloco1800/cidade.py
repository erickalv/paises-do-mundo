"""gazetteer: acha(nome,cc) -> pontos (GeoNames cities1000, CC BY 4.0). Nome@lat,lon passa direto."""
import csv,unicodedata,collections,re,os
AQ=os.path.dirname(os.path.abspath(__file__))
def n(s):
    s=s.replace('ł','l').replace('Ł','L').replace('ı','i').replace('ø','o').replace('đ','d').replace('Đ','D')
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower(); return re.sub(r"[^a-z0-9]+",' ',s.replace("'",'').replace('"','')).strip()
G=collections.defaultdict(list)
for r in csv.DictReader(open(AQ+'/gaz/cidades.csv')): G[n(r['name'])].append((float(r['lat']),float(r['lon']),r['cc'],r['admin1']))
def acha(nome,cc):
    if '@' in nome: a,b=nome.split('@')[1].split(','); return [(float(a),float(b),'','')]
    nome,_,reg=nome.partition('#'); return [x for x in G[n(nome)] if x[2] in cc.split(',') and n(x[3]).startswith(n(reg))]
def le(regiao=None):
    out=collections.defaultdict(list)
    for l in open(AQ+'/pontos36.txt'):
        if not l.strip() or l[0]=='#': continue
        r,cc,f,an,t=l.rstrip('\n').split('|'); a,b=map(int,an.split('-'))
        for x in t.split(';'):
            q=acha(x,cc)
            if not q: out['?'].append((r,x)); continue
            if len(q)>1: out['~'].append((r,x,q))
            for y in range(a,b+1): out[r,y].append((q[0][0],q[0][1],f,re.split('[@#]',x)[0]))
    return out
if __name__=='__main__':
    o=le(); print('SEM:',o['?']); print('VARIOS:'); 
    for r,x,q in sorted(set((r,x,tuple(q)) for r,x,q in o['~'])): print(r,x,q)
    # conflito: mesma cidade em duas facções no ano
    for k,v in o.items():
        if k in('?','~'): continue
        d=collections.defaultdict(set)
        for a,b,f,x in v: d[x].add(f)
        for x,s in d.items():
            if len(s)>1: print('CONFLITO',k,x,s)
