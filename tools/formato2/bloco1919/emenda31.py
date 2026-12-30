"""m3.pkl (divisão do mundo 1919-1945 + zonas) + bloco 1946-2026 -> bloco.pkl; bandeira, dono e forma de Estado por ano"""
import pickle,json,re
F3,NM,US=pickle.load(open('m3.pkl','rb')); F,E=pickle.load(open('/home/user/b23/bloco.pkl','rb')); ER=pickle.load(open('eras.pkl','rb'))
ANOS=range(1919,1946); LT=json.load(open('/home/user/paises-do-mundo/android/app/src/main/assets/leaders.json'))['t']
FI={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open('fichas31.txt') if l.strip() and l[0]!='#'}
FT={'Cidade do Vaticano':'Estado papal (teocracia)','Cirenaica (administração britânica)':'Território sob administração militar britânica','Tripolitânia (administração britânica)':'Território sob administração militar britânica','Fezzan-Ghadames (administração francesa)':'Território administrado','Ilhas Ryukyu (governo militar dos EUA)':'Território ocupado','Jan Mayen (Noruega)':'Território (Noruega)','República Popular Soviética de Bukhara':'República soviética','República Popular Soviética de Corásmia':'República soviética'}   # sem ficha de governo no app
def junta(d):
    o=[]
    for y,v in sorted(d.items()):
        if v is None: continue
        if o and o[-1][1]==y-1 and o[-1][2]==v: o[-1][1]=y
        else: o.append([y,y,v])
    return o
# ---- territórios do bloco seguinte que já existiam: primeiro ano em 31/dez
DESDE=dict.fromkeys('gwadar kuria-muria kamaran india-francesa damao-diu'.split(),1919)|{'ima-oma':1919,'zona-neutra':1922,'zona-neutra-kuwait':1922,'ogaden-britanico':1941,'porkkala':1944}|dict.fromkeys('marca-juliana dodecaneso ustrzyki sokal tres-distritos porto-artur indonesia-republica volta-niger volta-sudao coreia-norte-38 coreia-sul-38 alemanha-eua alemanha-uk alemanha-fr alemanha-urss berlim-aliada austria-eua austria-uk austria-fr austria-urss viena'.split(),1945)
B=[]
for f in F:
    k=f['e'][2:]
    if k in DESDE and f['y0']==1946: f=dict(f,y0=DESDE[k])
    B.append(dict(f,z=1))
E={k:dict(v) for k,v in E.items()}
E['b-tres-distritos']['nomes']=[[1945,1945,'República do Turquestão Oriental (Ili)'],[1946,9999,'Três Distritos (Ili, Tarbagatai e Altai)']]
# ---- a divisão do mundo: só formas de algum ano em que o chão difere do mapa atual
usados=set(); semt=set()
for f in F3:
    n=NM[f['e']]
    if not any(y in US[n] for y in range(f['y0'],f['y1']+1)): continue
    B.append({k:f[k] for k in 'e y0 y1 c f g z'.split()}); usados.add(n)
fora=lambda n,y:min((abs(z-y),z) for z in ANOS if n in ER[z])[1]
for n in sorted(usados):
    e='c-'+next(k for k,v in NM.items() if v==n)[2:]; an=[y for f in B if f['e']==e for y in range(f['y0'],f['y1']+1)]
    if n in FI:
        t,sit,b,art=FI[n]; band={y:(ER[y].get(b[1:]) or ('h:es36' if b=='=Espanha' else None,))[0] if b[0]=='=' else b for y in an}; assert all(band.values()),(n,band)
        E[e]=dict(nomes=[[-9999,9999,n]],sit=sit,fontes=['Wikipedia: '+art],band=junta(band),t=junta({y:t for y in an}),forma=None)
    else:
        v={y:ER[y].get(n) or ER[fora(n,y)][n] for y in an}; l=LT.get(n,[]); t={}
        for y in an:
            q=min(l,key=lambda s:max(s[0]-y,y-s[1],0),default=None)
            if q: t[y]=q[2]
        if not t: t={y:FT[n] for y in an} if n in FT else semt.add(n) or {}
        E[e]=dict(nomes=[[-9999,9999,n]],sit='',dono=junta({y:x[1] for y,x in v.items()}),fontes=['nome, bandeira e governo do mapa atual do app'],band=junta({y:x[0] for y,x in v.items()}),t=junta(t),forma=None)
# ---- líderes e religião dos territórios novos
por={x['nomes'][0][2]:x for k,x in E.items() if k[:2]=='c-'}
for l in open('lideres31.txt'):
    if l[0]=='#': continue
    n,a,b,q,c,art=l.rstrip('\n').split('|'); x=por[n]
    for k,v in(('l',q),('c',c),('lp','|en:'+art)): x.setdefault(k,[]).append([int(a),int(b),v])
for l in open('religiao31.txt'):
    if l[0]=='#': continue
    r,N=l.rstrip('\n').split('|')
    for n in N.split(';'): por[n]['r']=[[1919,1945,r]]
print('sem forma de Estado',sorted(semt)); vivos={f['e'] for f in B}; E={k:v for k,v in E.items() if k in vivos}
pickle.dump((B,E),open('bloco.pkl','wb')); print(len(B),'formas',len(E),'entidades')
