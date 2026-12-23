"""onde_nome.py PASTA_BNN 'regex' [ano1 ano2]: em que anos e onde (área em graus² e um ponto) está cada território cujo nome casa"""
import pickle,sys,re
F,E=pickle.load(open(f'/home/user/{sys.argv[1]}/bloco.pkl','rb'))[:2]; rx=re.compile(sys.argv[2]); a=int(sys.argv[3]) if len(sys.argv)>3 else -9999; b=int(sys.argv[4]) if len(sys.argv)>4 else 9999
for f in sorted(F,key=lambda f:(f['e'],f['y0'])):
    if f['y1']<a or f['y0']>b: continue
    for x,z,n in E[f['e']]['nomes']:
        if x<=min(b,f['y1']) and z>=max(a,f['y0']) and rx.search(n):
            p=f['g'].representative_point(); print(n,max(f['y0'],x),min(f['y1'],z),f['e'],round(f['g'].area,3),round(p.x,2),round(p.y,2))
