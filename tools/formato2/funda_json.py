"""Reaplica funda.txt num arquivo de fichas já montado (bNN-hist2.json): uso: funda_json.py bNN. Serve quando a tabela ganhou linhas depois do início da montagem."""
import sys,json,os,shutil
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import reforma
b=sys.argv[1]; p=f'/home/user/{b}/{b}-hist2.json'; J=json.load(open(p))
def acha(o):
    return o if any(isinstance(v,dict) and 'n' in v for v in o.values()) else next(r for r in (acha(v) for v in o.values() if isinstance(v,dict)) if r)
U=J['u'] if 'u' in J else acha(J)
E={k:dict(nomes=[list(x) for x in v['n']],t=[list(x) for x in v['t']] if v.get('t') else None) for k,v in U.items() if isinstance(v,dict) and v.get('n')}
antes={k:json.dumps(v['nomes']) for k,v in E.items()}
reforma.funda(E)
m=[k for k in E if json.dumps(E[k]['nomes'])!=antes[k]]
for k in m:
    U[k]['n']=E[k]['nomes']
    if E[k]['t']: U[k]['t']=E[k]['t']
    print(k,[x for x in E[k]['nomes']][:4])
shutil.copy(p,p+'.antes'); json.dump(J,open(p,'w'),ensure_ascii=False,separators=(',',':'))
