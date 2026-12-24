"""python3 anacro.py bNN ANO [bMM ANO2]: logo depois da emenda, os nomes que o app mostraria no ANO (visiveis.py + funda.txt) e que
(1) têm artigo com fundação posterior ao ano, ou (2) não apareciam no ANO2 do bloco mais novo. Acha nome de século errado antes de montar."""
import sys,re,os,glob,subprocess
AQ=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,AQ); import remenda
F={}; ART={}
for a in sorted(glob.glob(AQ+'/b[3-7][0-9]/fichas*.txt')):
    for l in open(a):
        q=l.rstrip('\n').split('|')
        if len(q)==5 and l[0]!='#': ART[q[0]]=q[4]
ART.update({n:v[3] for n,v in remenda.FICHA.items()})
for l in open(AQ+'/funda.txt'):
    q=l.rstrip('\n').split('|')
    if len(q)==5 and l[0]!='#': F.setdefault(q[0],[]).append((int(q[1]),q[2])); ART.setdefault(q[2],q[4].split(';')[0])
def mostra(v,a):
    vi=set()
    while v not in vi:
        vi.add(v); c=[(u,x) for u,x in F.get(v,[]) if a<=u]
        if c: v=min(c)[1]
    return v
def ini(t):
    try: s=open(AQ+'/b57/wiki/'+t+'.txt').read(9000)
    except OSError: return
    q=re.search(r'\|\s*year_start\s*=\s*(?:\{\{circa\|)?[^\d\n|]{0,12}(\d{3,4})',s); return q and int(q[1])
def lista(b,a):
    f=f'/tmp/vis_{b}_{a}.txt'
    subprocess.run([sys.executable,AQ+'/visiveis.py',b,str(a)],stdout=open(f,'w'),check=True); D={}
    for l in open(f):
        r=re.match(r'(.*?) \[(.*)\]$',l.strip())
        if r: D.setdefault(mostra(r[1],a),[]).append((r[1],r[2]))
        elif l.startswith('SEM PONTO'):
            for n in l.split(':',1)[1].split(';'): D.setdefault(mostra(n.strip(),a),[]).append((n.strip(),'pequeno'))
    return D
b,a=sys.argv[1],int(sys.argv[2]); L=lista(b,a); print('== fundação posterior a',a)
for n,v in sorted(L.items()):
    y=ART.get(n) and ini(ART[n])
    if y and y>a: print(y,'|',n,'|',ART[n],'|',v[0][1])
if len(sys.argv)>4:
    M=lista(sys.argv[3],int(sys.argv[4])); print('== não apareciam em',sys.argv[4]); print(' · '.join(f"{n} [{v[0][1]}]" for n,v in sorted(L.items()) if n not in M))
    print('== só em',sys.argv[4]); print(' · '.join(f"{n} [{v[0][1]}]" for n,v in sorted(M.items()) if n not in L))
