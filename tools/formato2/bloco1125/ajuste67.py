"""python3 ajuste67.py b67-hist2.json: dois nomes que as provas acharam depois da montagem. As mesmas correções já estão em remenda.py e funda.txt para as próximas montagens; aqui só muda a ficha, sem refazer as formas."""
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
json.dump(d,open(p,'w'),ensure_ascii=False,separators=(',',':'))
for k in ('c-polonia-boleslau-iii-o-boca-torta','c-carlucos-vassalos-dos-kara-khitai'): print(k,U[k]['n'],U[k]['o'])
