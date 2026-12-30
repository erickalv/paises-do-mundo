"""python3 ajuste72.py b72-hist2.json: textos de ficha que as provas acharam depois da montagem. As mesmas correções já estão em remenda.py e funda.txt para as próximas montagens; aqui só muda a ficha, sem refazer as formas."""
import json,sys
p=sys.argv[1]; d=json.load(open(p)); U=d['u']
def corta(k,ano,antes,depois):
    """ano = último ano do trecho antigo; antes/depois = campos novos de cada lado (None = apaga o campo)"""
    u=U[k]
    for c in set(antes)|set(depois)|{x for x in u if x!='p'}:
        o=[]
        for a,z,v in u.get(c,[]):
            if a<=ano: o.append([a,min(z,ano),antes.get(c,v)])
            if z>ano: o.append([max(a,ano+1),z,depois.get(c,v)])
        o=[t for t in o if t[2] is not None]
        if o: u[c]=o
        else: u.pop(c,None)
if len(U['c-polonia-boleslau-iii-o-boca-torta']['n'])==1:
    g=U['c-grande-polonia-mieszko-o-velho']; at=lambda c:next((v for a,z,v in g[c] if a<=1138<=z),None)
    corta('c-polonia-boleslau-iii-o-boca-torta',1137,{},{c:at(c) for c in ('n','o','t')})   # Boleslau III morreu em outubro de 1138
if len(U['c-carlucos-vassalos-dos-kara-khitai']['n'])==1:
    corta('c-carlucos-vassalos-dos-kara-khitai',1133,{'n':'Carlucos','o':'de Almaliq, vassalo dos caracânidas do leste','t':'Principado'},{})   # os Kara Khitai só chegam a Balasagun em 1134
# 30/12: Irlanda gaélica depois da invasão normanda e Gibraltar castelhana de 1309 a 1333
u=U['c-reinos-gaelicos-da-irlanda']; f=u['o'][0][0]; z=u['o'][-1][1]; s1='Connacht, Tír Eoghain, Munster, Leinster e outros, sob um alto rei contestado'
u['o']=[[f,1171,s1],[1172,1234,'Tír Eoghain, Tír Conaill, Thomond, Desmond, Connacht e outros, sem rei comum de fato'],[1235,z,'Tír Eoghain, Tír Conaill, Airgíalla, Thomond, Desmond e outros, sem rei comum']]
u=U['c-coroa-de-castela']; u['o']=[t for t in u['o'] if t[0]>=1475]
for c in ('l','c','lp'):
    for t in u[c]:
        if t[1]==1324: t[1]=1332
# Herberto II do Maine morreu em março de 1062; em 31/12 quem tinha Le Mans era Gualtério do Vexin, até Guilherme tomar o condado em 1063
if len(U['c-condado-do-maine-herberto-ii']['n'])==1:
    corta('c-condado-do-maine-herberto-ii',1061,{'o':'de Herberto II, protegido de Guilherme da Normandia'},{'n':'Condado do Maine (Gualtério do Vexin)','o':'de Gualtério, conde do Vexin, contra Guilherme da Normandia, que tomou o condado em 1063'})
for k,u in U.items():
    for q in u.get('t',[]):
        if q[2]=='Reitorado': q[2]='Reitorado do Sacro Império'
# o texto do Império fala de 1175 a 1197; antes disso fica só a primeira parte
u=U['c-sacro-imperio-romano']; t0='governo direto do imperador, onde não havia príncipe ou cidade com nome próprio'; o=[]
for a,z,t in u['o']:
    if t.startswith(t0+'; de 1175') and a<1175: o.append([a,min(z,1174),t0]); a=1175
    if a<=z: o.append([a,z,t])
u['o']=o
json.dump(d,open(p,'w'),ensure_ascii=False,separators=(',',':'))
for k in ('c-polonia-boleslau-iii-o-boca-torta','c-carlucos-vassalos-dos-kara-khitai'): print(k,U[k]['n'],U[k]['o'])
