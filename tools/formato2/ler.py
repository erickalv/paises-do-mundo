"""python3 -I ler.py "Título" 'regex' [n] [largura]: trechos do artigo guardado (b57/wiki) em volta de cada ocorrência"""
import re,sys,glob,os
t,r=sys.argv[1:3]; n=int(sys.argv[3]) if len(sys.argv)>3 else 5; w=int(sys.argv[4]) if len(sys.argv)>4 else 220
p=next((q for q in ('/home/user/b57/wiki/'+t+'.txt',*glob.glob('/home/user/b*/wiki/'+glob.escape(t)+'.txt')) if os.path.exists(q)),None)
print('---',t,'' if p else 'NÃO HÁ')
if p:
    s=open(p,errors='replace').read(); u=-1; k=0
    for m in re.finditer(r,s):
        if m.start()<u: continue
        a=max(0,m.start()-w); u=m.end()+w; print('•',re.sub(r'\s+',' ',s[a:u])); k+=1
        if k>=n: break
