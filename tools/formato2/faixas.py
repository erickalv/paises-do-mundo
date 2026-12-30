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
json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':')); print('descrições cortadas em',k,'territórios')
