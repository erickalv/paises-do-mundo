"""python3 -I fundacao.py bNN [ANO1 ANO2]: nomes que aparecem antes do year_start da ficha (infobox) do artigo em inglês. Só aponta: conferir um a um"""
import json,re,sys,glob,os
b=sys.argv[1]; Y1,Y2=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (-9999,9999)
art={}
for a in sorted(glob.glob('/home/user/b[3-7][0-9]/fichas*.txt')):
    for l in open(a):
        q=l.rstrip('\n').split('|')
        if len(q)==5 and l[0]!='#': art[q[0]]=q[4]
for l in open('/home/user/funda.txt'):
    q=l.rstrip('\n').split('|')
    if len(q)==5: art.setdefault(q[2],q[4])
W='/home/user/b57/wiki/'; ini={}
def comeco(t):
    if t not in ini:
        try: s=open(W+t+'.txt').read(9000)
        except OSError: s=''
        m=re.search(r'\|\s*year_start\s*=\s*(?:\{\{circa\|)?[^\d\n|]{0,12}(\d{3,4})',s); ini[t]=int(m[1]) if m else None
    return ini[t]
d=json.load(open(f'/home/user/{b}/{b}-hist2.json')); L=[]
for k,u in d['u'].items():
    if k[:2]!='c-' or not u.get('p'): continue
    p0=min(q[0] for q in u['p'])
    for i,(a,z,n) in enumerate(u['n']):
        a=max(a,p0); t=art.get(n); y=t and comeco(t)
        if y and a<y-1 and Y1<=a<=Y2: L.append((a,y,n,t))
print(len(L)); [print(*x,sep=' | ') for x in sorted(L)]
