import re,os,sys
def g(a,rx,n=4,w=130):
    f='wiki/'+a.replace('/','_')+'.txt'
    if not os.path.exists(f): print('##',a,'NÃO BAIXADO'); return
    s=open(f).read(); print('##',a); k=0
    for m in re.finditer(rx.replace('(?i)',''),s,re.I):
        print('   ',re.sub(r'\s+',' ',s[max(0,m.start()-w//2):m.end()+w])); k+=1
        if k>=n: break
for l in sys.stdin:
    p=l.rstrip('\n').split('|',1); g(p[0],p[1] if len(p)>1 else r'(?i)reign\s*=|(?<=\n)\|\s*term_start|succession\s*=')
