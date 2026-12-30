"""lista_bloco.py PASTA_BNN ANO ['regex']: nomes em vigor no ano, tirados do bloco.pkl (antes de finaliza.py), com a área em graus²"""
import pickle,sys,re,collections
F,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))[:2]; y=int(sys.argv[2]); rx=re.compile(sys.argv[3]) if len(sys.argv)>3 else None
A=collections.Counter()
for f in F:
    if f['y0']<=y<=f['y1']:
        v=E[f['e']]; n=next((n for a,b,n in v['nomes'] if a<=y<=b),'?? '+f['e']); A[n]+=f['g'].area
print('; '.join(n for n in sorted(A) if not rx or rx.search(n)))
