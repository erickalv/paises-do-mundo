"""bloco.pkl -> docs/bloco1946/territorios.md e artigos-wikipedia.json. python3 documenta.py PASTA"""
import pickle,sys,json,os
from zonas import km2
F,E=pickle.load(open('bloco.pkl','rb')); D=sys.argv[1]; n=lambda x:f'{x:,.0f}'.replace(',','.'); fx=lambda a,b:str(a) if a==b else f'{a}–{b}'
L=['# Bloco 2.3 (1946–1974): quem está no mapa, em que anos e por qual fonte','','Gerado de `tools/formato2/bloco1946/documenta.py`. Vale a situação em 31/dez. Só estão aqui os territórios que existem antes de 1975; os que continuam depois mostram a faixa inteira. "Solta" = linha tracejada, porque a borda exata vem de cidades, províncias ou descrição, não de uma fronteira marcada. As versões dos artigos estão em `artigos-wikipedia.json`.','','| Território no app | Anos | Situação escrita na ficha | Área por período | Linha | Fontes |','|---|---|---|---|---|---|']
T=set(); q=0
for e,x in E.items():
    S=[s for s in F if s['e']==e]
    if not S or S[0]['y0']>1974: continue
    q+=1; fr=[]; ar={}
    for s in S:
        if s['y0']<1975: ar[(s['y0'],s['y1'])]=ar.get((s['y0'],s['y1']),0)+km2(s['g'])
        for f in([s['f']] if s['y0']<1975 else []): fr.append(f)
    for f in x['fontes']+fr: 
        if f.startswith('Wikipedia: ') : T.add(f[11:].rsplit(' (',1)[0] if not os.path.exists('art/'+f[11:].replace('/','_')+'.json') else f[11:])
    fo=list(dict.fromkeys(fr+x['fontes'])); c={s['c'] for s in S if s['y0']<1975}
    L.append('| '+' | '.join([' / '.join(dict.fromkeys(m[2] for m in x['nomes'] if m[0]<=S[-1]['y1'] and m[1]>=S[0]['y0'])),', '.join(dict.fromkeys([fx(S[0]['y0'],S[-1]['y1'])])),x['sit'],'; '.join(f'{fx(*k)}: {n(a)} km²' for k,a in ar.items()),'firme' if c=={2} else 'solta' if 2 not in c else 'firme e solta','; '.join(fo)])+' |')
open(D+'/territorios.md','w').write('\n'.join(L)+'\n'); print(q,'territórios;',sum(s['y0']<1975 for s in F),'formas')
A={}
for f in os.listdir('art'): r=json.load(open('art/'+f)); A[r[2]]=[r[0],r[1]]
json.dump(dict(sorted(A.items())),open(D+'/artigos-wikipedia.json','w'),ensure_ascii=False,indent=0)
print('citados sem versão baixada:',sorted(t for t in T if not os.path.exists('art/'+t.replace('/','_')+'.json')))
