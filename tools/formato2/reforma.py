"""Religião e descrição que só valem desde um ano (reforma.txt e textos.txt): corrige os anos antes da mudança. Chamado por finaliza.py em todos os blocos."""
import os
P=os.path.dirname(os.path.abspath(__file__))
def _le(f): return [l.rstrip('\n').split('|') for l in open(os.path.join(P,f)) if l.strip() and l[0]!='#']
PROT='Cristianismo protestante'
def religiao(r,ult,velha):
    """trechos [ano, ano, religião] com a antiga até ult; se a data exata não é conhecida (ult=1517), nada de 1518 a 1554"""
    ini=1555 if ult==1517 else ult+1; q=[]
    for a,b,x in r:
        if a<=ult and velha: q.append([a,min(b,ult),velha])
        if b>=ini: q.append([max(a,ini),b,x])
    return q
def aplica(E):
    R={n:(int(u),v) for n,u,v,_ in _le('reforma.txt')}; T={n:(int(a),t) for n,a,t in _le('textos.txt')}; nr=nt=0
    for v in E.values():
        nomes={q[2] for q in v['nomes']}
        for n in nomes&set(R):
            if v.get('r') and any(x!=R[n][1] and a<=R[n][0] for a,_,x in v['r']): v['r']=religiao(v['r'],*R[n]); nr+=1; break
        for n in nomes&set(T):
            if v.get('sit') and 'dono' not in v: v['sit_de']=T[n]; nt+=1; break
    print('religião corrigida em',nr,'territórios; descrição em',nt); return E
def funda(E):
    """nome e forma de Estado de antes da fundação (funda.txt): só muda o que aparece no app, não a identidade usada pelas emendas"""
    F={l[0]:(int(l[1]),l[2],l[3]) for l in _le('funda.txt')}; k=0
    for v in E.values():
        o=[]; ult=None
        for a,b,n in v['nomes']:
            u,x,t=F.get(n,(a-1,n,None))
            if a<=u: o.append([a,min(b,u),x]); ult=(min(b,u),t); k+=1
            if b>u: o.append([max(a,u+1),b,n])
        if ult:
            v['nomes']=o
            if v.get('t'): v['t']=[q for a,b,x in v['t'] for q in ([[a,min(b,ult[0]),ult[1]]] if a<=ult[0] else [])+([[max(a,ult[0]+1),b,x]] if b>ult[0] else [])]
    print('nome de antes da fundação em',k,'territórios')
def descricao(v,y0,y1):
    """a descrição por trechos de anos, para o arquivo de fichas"""
    a,t=v.get('sit_de',(y0,''))
    q=[[y0,min(y1,a-1),t]] if t and y0<a else []
    return q+([[max(y0,a),y1,v['sit']]] if y1>=a else [])
