"""python3 faixas.py bNN: aplica faixas.txt em bNN/bNN-hist2.json: a descrição que fala de um governante ou de um fato de poucos anos só aparece nesses anos. Pode rodar mais de uma vez"""
import json,os,sys
P=os.path.dirname(os.path.abspath(__file__)); f=os.path.join(P,sys.argv[1],sys.argv[1]+'-hist2.json'); d=json.load(open(f)); U=d['u']; k=0
for l in open(os.path.join(P,'faixas.txt')):
    if not l.strip() or l[0]=='#': continue
    e,t,a,z=l.rstrip('\n').split('|'); a=int(a); z=int(z)
    if e not in U or not any(q[2].startswith(t) for q in U[e].get('o',[])): print('não achado:',e,t); continue
    o=[q if not q[2].startswith(t) else [max(a,q[0]),min(z,q[1]),q[2]] for q in U[e]['o']]; o=[q for q in o if q[0]<=q[1]]
    if o!=U[e]['o']: k+=1
    if o: U[e]['o']=o
    else: del U[e]['o']
# regra geral: frase que só fala de fatos de mais de 250 anos depois não aparece (o fim de um reino em 1804 na ficha do ano 1000)
import re
ROM={'XII':12,'XIII':13,'XIV':14,'XV':15,'XVI':16,'XVII':17,'XVIII':18,'XIX':19}; m=0
for e,u in U.items():
    if 'o' not in u: continue
    o=[]
    for a,z,t in u['o']:
        A=[int(x) for x in re.findall(r'(?<![\d.])([5-9]\d\d|1\d\d\d)(?![\d.])',t)]+[100*ROM[x]-99 for x in re.findall(r'século (X[IV]+)',t) if x in ROM]
        i=max(a,min(A)-250) if A else a
        if i>a and 'Sacro Império' in t:   # o app agrupa os Estados do Império por esta frase: fica o começo dela, sem os fatos tardios
            c=re.split(r'[,;]',t)[0]; o.append([a,min(z,i-1),c if 'Sacro Império' in c and not re.search(r'\d',c) else 'no Sacro Império'])
        if i<=z: o.append([i,z,t])
    if o!=u['o']: m+=1
    if o: u['o']=o
    else: del u['o']
print('frases de séculos depois cortadas em',m,'territórios')
json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':')); print('descrições cortadas em',k,'territórios')
