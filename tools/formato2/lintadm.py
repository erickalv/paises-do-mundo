"""confere os nomes de adm('PAÍS','Província',...) nos arquivos dados: python3 lintadm.py arq.py ...; com -l PAÍS lista os nomes
também entende os atalhos (e_=lambda *n:adm('ESP',*n)) e provincias(('PAÍS','Província'))"""
import json,re,sys,collections
A=collections.defaultdict(set)
for f in json.load(open('/home/user/work/dl/admin1.geojson'))['features']: A[f['properties']['adm0_a3']].add(f['properties']['name'])
if sys.argv[1]=='-l':
    for k in sys.argv[2:]: print(k,sorted(map(str,A[k])))
    sys.exit()
STR=r"((?:\s*(?:'[^']*'|\"[^\"]*\")\s*,?)+)\)"
for a in sys.argv[1:]:
    s=open(a).read(); L=[(m[1],m[2]) for m in re.finditer(r"adm\('([A-Z]{3})',"+STR,s)]+[(m[1],m[2]) for m in re.finditer(r"\('([A-Z]{3})',"+STR,s)]
    for f,k in set(re.findall(r"\b(\w+)=lambda \*(?:\w+):\s*adm\('([A-Z]{3})',\*",s)): L+=[(k,m[1]) for m in re.finditer(r"(?<![\w.'])"+f+r"\("+STR,s)]
    for k,l in sorted(set(L)):
        if k not in A: continue
        for x in re.findall(r"'([^']*)'|\"([^\"]*)\"",l):
            n=x[0] or x[1]
            if n not in A[k]: print(a,k,n)
print('ok')
