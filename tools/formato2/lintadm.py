"""confere os nomes de adm('PAÍS','Província',...) nos arquivos dados: python3 lintadm.py arq.py ...; com -l PAÍS lista os nomes"""
import json,re,sys,collections
A=collections.defaultdict(set)
for f in json.load(open('/home/user/work/dl/admin1.geojson'))['features']: A[f['properties']['adm0_a3']].add(f['properties']['name'])
if sys.argv[1]=='-l':
    for k in sys.argv[2:]: print(k,sorted(map(str,A[k])))
    sys.exit()
for a in sys.argv[1:]:
    for m in re.finditer(r"adm\('([A-Z]{3})',((?:\s*(?:'[^']*'|\"[^\"]*\"),?)+)\)",open(a).read()):
        for x in re.findall(r"'([^']*)'|\"([^\"]*)\"",m[2]):
            n=x[0] or x[1]
            if n not in A[m[1]]: print(a,m[1],n)
print('ok')
