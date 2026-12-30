"""m3.pkl (divisão do mundo 1870-1899 + zonas) + bloco 1900-2026 -> bloco.pkl; bandeira, dono e forma de Estado por ano"""
import pickle,json,re
A,B1=1870,1899; B32='/home/user/b32/'
F3,NM,US=pickle.load(open('m3.pkl','rb')); F,E=pickle.load(open(B32+'bloco.pkl','rb')); ER={**pickle.load(open('/home/user/b31/eras.pkl','rb')),**pickle.load(open(B32+'eras.pkl','rb')),**pickle.load(open('eras.pkl','rb'))}
ANOS=range(A,B1+1); LT=json.load(open('/home/user/paises-do-mundo/android/app/src/main/assets/leaders.json'))['t']
FI={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open('fichas33.txt') if l.strip() and l[0]!='#'}
FT=dict.fromkeys(['Gran Chaco (qom, wichís, pilagás e outros povos)','Mashco Piro','Yaminawá','Yine'],'Povos indígenas')|{'Império de Kanem-Bornu':'Império','República de Uriankhai':'República','Sultanato de Bagirmi (protetorado francês)':'Protetorado','Sultanato de Wadai':'Sultanato','Tuaregues':'Povos independentes','Bagirmi (domínio de Rabih)': 'Estado vassalo', 'Califado de Sokoto': 'Califado', 'Canato de Kalat': 'Canato', 'Clãs somalis': 'Povos independentes', 'Estado de Tippu Tip (Utetera)': 'Estado de comerciantes', 'Estados de Borgu': 'Reinos', 'Império Luba': 'Império', 'Império Lunda': 'Império', 'Império Tuculor': 'Império', 'Império de Kong': 'Império', 'Oromos': 'Povos independentes', 'Puelmapu (mapuches, ranqueles e tehuelches)': 'Povos indígenas', 'Reino Kuba': 'Reino', 'Reino Lozi (Barotselândia)': 'Reino', 'Reino Tio (Anziku)': 'Reino', 'Reino Yeke (Garanganze)': 'Reino', 'Reino de Ankole': 'Reino', 'Reino de Buganda': 'Reino', 'Reino de Bunyoro': 'Reino', 'Reino de Kazembe': 'Reino', 'Reino de Ruanda': 'Reino', 'Reino do Benim': 'Reino', 'Reino do Daomé': 'Reino', 'Reinos mossis': 'Reinos', 'Sultanato de Bagirmi (tributário do Wadai)': 'Sultanato tributário', 'Wallmapu (mapuches independentes)': 'Povos indígenas'}   # nomes do app sem ficha de governo
def junta(d):
    o=[]
    for y,v in sorted(d.items()):
        if v is None: continue
        if o and o[-1][1]==y-1 and o[-1][2]==v: o[-1][1]=y
        else: o.append([y,y,v])
    return o
def cola(a,b):
    """segmentos deste bloco + os do seguinte; o que continua igual vira um só"""
    o=[list(x) for x in a or []]
    for x in b or []:
        if o and o[-1][1]==x[0]-1 and o[-1][2]==x[2]: o[-1][1]=x[1]
        else: o.append(list(x))
    return o
# ---- territórios do bloco seguinte que já existiam: primeiro ano em 31/dez
DESDE=dict.fromkeys('gwadar kuria-muria india-francesa damao-diu'.split(),1870); vistos=set()
B=[]
for f in F:
    k=f['e'][2:]
    if f['e'][:2]=='b-' and k in DESDE and f['y0']==1900: f=dict(f,y0=DESDE[k]); vistos.add(k)
    B.append(dict(f))
assert vistos==set(DESDE),set(DESDE)-vistos
E={k:dict(v) for k,v in E.items()}; de31={v['nomes'][0][2]:k for k,v in E.items() if k[:2]=='c-'}
# ---- a divisão do mundo: só formas de algum ano em que o chão difere do mapa atual
chave={n:k for k,n in NM.items()}; usados=set(); semt=set()
def ent(n):
    e=de31.get(n) or 'c-'+chave[n][2:]; assert e not in E or E[e]['nomes'][0][2]==n,(e,n); return e
for f in F3:
    n=NM[f['e']]
    if any(y in US[n] for y in range(f['y0'],f['y1']+1)): B.append(dict({k:f[k] for k in 'y0 y1 c f g z'.split()},e=ent(n))); usados.add(n)
fora=lambda n,y:min((abs(z-y),z) for z in ER if n in ER[z])[1]; por={}
for n in sorted(usados):
    e=ent(n); an=sorted({y for f in B if f['e']==e for y in range(f['y0'],min(f['y1'],B1)+1) if y<=B1}); x=E.get(e)
    if n in FI:
        t,sit,b,art=FI[n]; band={y:(ER[y].get(b[1:]) or (None,))[0] if b[0]=='=' else b for y in an}; assert all(band.values()),(n,band)
        v=dict(nomes=[[-9999,9999,n]],sit=sit,fontes=['Wikipedia: '+art],band=junta(band),t=junta({y:t for y in an}),forma=None)
    else:
        w={y:ER[y].get(n) or ER[fora(n,y)][n] for y in an}; l=LT.get(n,[]); t={}
        for y in an:
            q=min(l,key=lambda s:max(s[0]-y,y-s[1],0),default=None)
            if q: t[y]=q[2]
        if not t: t={y:FT[n] for y in an} if n in FT else semt.add(n) or {}
        v=dict(nomes=[[-9999,9999,n]],sit='',dono=junta({y:x_[1] for y,x_ in w.items()}),fontes=['nome, bandeira e governo do mapa atual do app'],band=junta({y:x_[0] for y,x_ in w.items()}),t=junta(t),forma=None)
    if x:
        for q in(x,v):
            if n in FI and not q.get('dono',1): del q['dono']   # sem dono no mapa do app: vale a situação escrita
        if ('dono' in x)!=('dono' in v):   # um lado com situação escrita, o outro com dono do mapa do app
            for q in(x,v):
                if 'dono' not in q: q['dono']=[[a,b,q['sit']] for a,b,_ in q['t']]
        for k in('band','t','dono'):
            if k in v: v[k]=cola(v[k],x.get(k))
        for k in('l','c','lp','r'):
            if k in x: v[k]=x[k]
        if n in FI: v['sit']=x['sit'] if n in FI and x['sit']==FI[n][1] else FI[n][1]
        v['fontes']=list(dict.fromkeys(v['fontes']+x['fontes']))
    E[e]=v; por[n]=v
# ---- líderes e religião dos territórios novos
L={}
for l in open('lideres33.txt'):
    if l[0]=='#': continue
    n,a,b,q,c,art=l.rstrip('\n').split('|')
    for k,v in(('l',q),('c',c),('lp','|en:'+art)): L.setdefault(n,{}).setdefault(k,[]).append([int(a),int(b),v])
for n,d in L.items():
    for k,v in d.items(): por[n][k]=cola(v,por[n].get(k))
for l in open('religiao33.txt'):
    if l[0]=='#': continue
    r,N=l.rstrip('\n').split('|')
    for n in N.split(';'): por[n]['r']=cola([[A,B1,r]],por[n].get('r'))
print('sem forma de Estado',sorted(semt)); vivos={f['e'] for f in B}; assert vivos<=set(E); E={k:v for k,v in E.items() if k in vivos}
print('fichas que continuam depois de 1899:',len([n for n in usados if n in de31]))
# ---- terras sem limite combinado (desertos, tribos, povos, emirados): linha solta até 1918; finaliza.py mantém firme o trecho que segue uma fronteira conhecida
SOLTAS=re.compile(r"^(Povos |Tribos |Clãs |Chefaturas |Tuaregues|Tuat|Emirados? (de Adrar|mouros|de Négede|de Jabal|de Asir)|Imamato do Iêmen|Sultanatos? (do Sul da Arábia|de Ili|dos Majeerteen|de Hobyo|de Sulu)|Estados (da Trégua|Shan|Karenni)|Karategin|Shughnan|Pamir|Cafiristão|Áreas tribais|Kuwait|Jarais|Sacalavas|Maguindanao|Reino Pondo|Xhosas|Puelmapu|Wallmapu|Gran Chaco|Mashco|Yaminawa|Yine|Chan Santa|Contestado|Rio de Oro)")
q=0
for f in B:
    if f['y0']<=1918 and f['c']==2 and f['e'][:2]=='c-' and SOLTAS.match(E[f['e']]['nomes'][0][2]): f['c']=0; q+=1
# de onde veio a linha, quando não é do Natural Earth nem do OpenHistoricalMap
CLIO=re.compile(r'^(Emirado de (Négede|Jabal Shammar)|Reino Merina|Principado da Bulgária|Rumélia Oriental)')
for f in B:
    if f['y0']<=1899 and f['f'].startswith('Natural Earth') and CLIO.match(E[f['e']]['nomes'][0][2]): f['f']+=' + Cliopatria'
print('linha solta em mais',q,'formas')
pickle.dump((B,E),open('bloco.pkl','wb')); print(len(B),'formas',len(E),'entidades')
