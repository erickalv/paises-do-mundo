"""regras.txt -> assets/grupos.json: que territórios da História fazem parte de um império maior, por nome e anos.
Uso: python3 tools/grupos/gera.py [--conta]   (acusa nome que não existe no mapa e nome que ficou sem nenhum ano)"""
import json,os,re,sys
from collections import defaultdict
AQUI=os.path.dirname(os.path.abspath(__file__)); ASSETS=os.path.join(AQUI,'../../android/app/src/main/assets/')
FIXO=-1100   # primeiro ano com algum grupo; antes de 1000 só junta o que o mapa já tem (Erick, 30/dez: "em toda a história")
def le(arq=os.path.join(AQUI,'regras.txt')):
    G=[]; linhas=[]
    for l in open(arq,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip() or l.startswith('#'): continue
        if l[0]==' ': linhas[-1]+=' '+l.strip()
        else: linhas.append(l)
    for l in linhas:
        if l[0]=='[':
            m=re.fullmatch(r'\[(\w+)\] (.+?) \| (-?\d+)-(-?\d+)( \| vinculo)?',l); assert m,l
            G.append(dict(id=m[1],nome=m[2],y=(int(m[3]),int(m[4])),vinculo=bool(m[5]),principal=[],regras=[]))
        elif l.startswith('principal:'): G[-1]['principal']=[x.strip() for x in l[10:].split(';') if x.strip()]
        else:
            m=re.match(r'([-+/]) (-?\d+)-(-?\d+) \|(.*)$',l); assert m,l
            G[-1]['regras'].append((m[1],int(m[2]),int(m[3]),[x.strip() for x in m[4].split(';') if x.strip()]))
    return G
def _nomes(a):
    import mapa
    return a,[u['n'] for u in mapa.unidades(a)]
def anos_do_mapa():
    """nome -> anos em que o app o mostra no mapa (o novo e o de sempre), como em GeoData.unitsOn"""
    from multiprocessing import Pool
    D=defaultdict(set)
    with Pool() as p:
        for a,ns in p.imap_unordered(_nomes,range(FIXO,1956),chunksize=8):
            for n in ns: D[n].add(a)
    return D
def trechos(s):
    out=[]
    for a in sorted(s):
        if out and a==out[-1][1]+1: out[-1][1]=a
        else: out.append([a,a])
    return out
def resolve(G,D):
    """para cada grupo: principal, dentro e cortado, como nome -> anos (só os que o mapa tem)"""
    erros=[]; soltos=[]
    def acha(itens,quem):
        out=[]
        for i in itens:
            if i[0]=='~': ns=[n for n in D if re.fullmatch(i[1:],n)]
            else: ns=[i] if i in D else []
            if not ns: erros.append(f'{quem}: não existe no mapa: {i}')
            out+=ns
        return out
    R=[]
    for g in G:
        faixa=set(range(g['y'][0],g['y'][1]+1)); visto=defaultdict(set); dentro=defaultdict(set); corte=defaultdict(set)
        principal={n:D[n]&faixa for n in acha(g['principal'],g['id'])}
        for tipo,a,b,itens in g['regras']:
            for n in acha(itens,g['id']):
                novos=(D[n]&faixa&set(range(a,b+1)))-visto[n]; visto[n]|=novos
                if tipo=='+': 
                    dentro[n]|=novos
                    if not novos: soltos.append(f'{g["id"]}: {n} ({a}-{b}) não acrescenta nenhum ano; no mapa: {trechos(D[n])}')
                if tipo=='/': corte[n]|=novos
        lim=lambda d:{n:s for n,s in d.items() if s}
        R.append(dict(g,principal=lim(principal),dentro=lim(dentro),corte=lim(corte)))
    # um território está inteiro num grupo só (os vínculos não contam: ali cada um segue separado)
    dono=defaultdict(dict)
    for r in R:
        if r['vinculo']: continue
        for parte in ('principal','dentro'):
            for n,s in r[parte].items():
                for a in s:
                    if a in dono[n]: erros.append(f'{n} {a}: em {dono[n][a]} e em {r["id"]}')
                    dono[n][a]=r['id']
        for n,s in r['corte'].items():
            for a in s:
                if a in dono[n]: erros.append(f'{n} {a}: inteiro em {dono[n][a]} e cortado em {r["id"]}')
    return R,sorted(set(erros)),soltos
def main():
    D=anos_do_mapa(); R,erros,soltos=resolve(le(),D); cor=json.load(open(os.path.join(AQUI,'cores.json')))   # cores.py
    out=[]
    for r in R:
        o=dict(id=r['id'],n=r['nome'],p={n:trechos(s) for n,s in sorted(r['principal'].items())},m={n:trechos(s) for n,s in sorted(r['dentro'].items())})
        if r['vinculo']: o['t']='vinculo'
        elif r['id'] in cor: o['k']=cor[r['id']]
        else: print('aviso',r['id'],'sem cor: rodar cores.py e gera.py de novo')
        if r['corte']: o['c']={n:trechos(s) for n,s in sorted(r['corte'].items())}
        out.append(o)
        anos=set().union(*r['principal'].values(),*r['dentro'].values()) if r['dentro'] else set()
        print(f"{r['id']}{' (vínculo)' if r['vinculo'] else ''}: {len(r['principal'])} principais, {len(r['dentro'])} Estados, {len(r['corte'])} cortados, anos {trechos(anos)}")
    for e in erros: print('ERRO',e)
    for e in soltos: print('aviso',e)
    if erros: sys.exit(1)
    if '--conta' not in sys.argv:
        json.dump(out,open(ASSETS+'grupos.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':')); print(os.path.getsize(ASSETS+'grupos.json'),'bytes')
if __name__=='__main__': main()
