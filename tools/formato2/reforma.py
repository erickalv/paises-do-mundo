"""Religião e descrição que só valem desde um ano (reforma.txt e textos.txt): corrige os anos antes da mudança. Chamado por finaliza.py em todos os blocos."""
import os
P=os.path.dirname(os.path.abspath(__file__))
def _le(f): return [l.rstrip('\n').split('|') for l in open(os.path.join(P,f)) if l.strip() and l[0]!='#']
PROT='Cristianismo protestante'; LAMA='Teocracia budista (dalai-lama)'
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
    for v in E.values():   # o governo do dalai-lama só começa em 1642: antes, os mosteiros de Sakya (até 1353) e as dinastias seculares. Wikipedia: Sakya, Phagmodrupa dynasty, Ganden Phodrang
        if any(x==LAMA and a<1642 for a,_,x in v.get('t') or []):
            v['t']=[[max(a,c),min(b,d),y] for a,b,x in v['t'] for c,d,y in (((-9999,1246,'Reinos e chefias locais'),(1247,1353,'Governo religioso'),(1354,1641,'Reino'),(1642,9999,LAMA)) if x==LAMA else ((a,b,x),)) if max(a,c)<=min(b,d)]
    print('religião corrigida em',nr,'territórios; descrição em',nt); return E
def funda(E):
    """nome e forma de Estado de antes da fundação (funda.txt): só muda o que aparece no app, não a identidade usada pelas emendas. O nome antigo pode ter a sua própria linha"""
    F={l[0]:(int(l[1]),l[2],l[3]) for l in _le('funda.txt')}; k=0
    def parte(a,b,n,t=None):
        """[(ano, ano, nome, forma de Estado antiga ou None)]"""
        if n not in F or a>F[n][0]: return [(a,b,n,t)]
        u,x,f=F[n]; return parte(a,min(b,u),x,f)+([(u+1,b,n,t)] if b>u else [])
    for v in E.values():
        o=[q for a,b,n in v['nomes'] for q in parte(a,b,n)]
        if not any(q[3] for q in o): continue
        k+=1; v['nomes']=[[a,b,n] for a,b,n,_ in o]
        if v.get('t'): v['t']=[q for a,b,_,f in o for q in ([[max(a,min(x[0] for x in v['t'])),min(b,max(x[1] for x in v['t'])),f]] if f else [[max(a,c),min(b,d),x] for c,d,x in v['t']]) if q[0]<=q[1]]
    print('nome de antes da fundação em',k,'territórios')
def descricao(v,y0,y1):
    """a descrição por trechos de anos, para o arquivo de fichas"""
    a,t=v.get('sit_de',(y0,''))
    q=[[y0,min(y1,a-1),t]] if t and y0<a else []
    return q+([[max(y0,a),y1,v['sit']]] if y1>=a else [])
