"""bloco.pkl -> docs/bloco1525/territorios.md: só os territórios criados neste bloco. python3 documenta.py PASTA"""
import pickle,sys
from zonas import km2
F,E=pickle.load(open('bloco.pkl','rb')); D=sys.argv[1]; n=lambda x:f'{x:,.0f}'.replace(',','.'); fx=lambda a,b:str(a) if a==b else f'{a}–{b}'
NOVOS=[l.split('|')[0] for l in open('fichas51.txt') if l.strip() and l[0]!='#']
L=['# Bloco 3.11a (1525–1549): territórios que o mapa antigo não mostrava','','Gerado de `tools/formato2/bloco1525/documenta.py`. Vale a situação em 31/dez. "Solta" = linha tracejada, porque a borda vem das cidades de `pontos51.txt` ou de uma descrição. Além destes, os outros países do período foram redesenhados com as fronteiras do ano (Natural Earth e OpenHistoricalMap), com o nome, a bandeira e o governo que o app já dava.','','| Território no app | Anos | Situação ou dono | Área no primeiro e no último ano | Linha | Fontes |','|---|---|---|---|---|---|']
por={x['nomes'][-1][2]:k for k,x in E.items() if k[:2]=='c-'}
for nome in sorted(NOVOS):
    e=por.get(nome); S=sorted((s for s in F if s['e']==e),key=lambda s:s['y0'])
    if not S: print('sem forma:',nome); continue
    an=sorted({y for s in S for y in range(s['y0'],s['y1']+1)}); fa=[]
    for y in an:
        if fa and fa[-1][1]==y-1: fa[-1][1]=y
        else: fa.append([y,y])
    ar=lambda y:n(sum(km2(s['g']) for s in S if s['y0']<=y<=s['y1'])); c={s['c'] for s in S}; x=E[e]
    L.append('| '+' | '.join([nome,', '.join(fx(*f) for f in fa),x['sit'],f'{ar(an[0])} km²' if len(an)==1 else f'{ar(an[0])} km²; {ar(an[-1])} km²','firme' if c=={2} else 'solta' if 2 not in c else 'firme e solta','; '.join(dict.fromkeys([s['f'] for s in S]+x['fontes']))])+' |')
open(D+'/territorios.md','w').write('\n'.join(L)+'\n'); print(len(L)-6,'territórios')
