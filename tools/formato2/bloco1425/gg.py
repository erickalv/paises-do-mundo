"""trechos dos artigos guardados: python3 gg.py < linhas 'artigo|regex|n'"""
import re,sys,os
for l in sys.stdin:
    if not l.strip(): continue
    a,r,n=l.rstrip('\n').rsplit('|',2) if l.count('|')==2 else (l.split('|')[0],'|'.join(l.rstrip('\n').split('|')[1:-1]),l.rstrip('\n').split('|')[-1])
    f=f'wiki/{a}.txt'
    if not os.path.exists(f): print('##',a,'(sem)'); continue
    t=open(f).read(); t=re.sub(r'<ref[^>]*/>|<ref.*?</ref>','',t,flags=re.S); t=re.sub(r'\{\{[^{}]*\}\}','',t); t=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',t)
    print('##',a); k=0; fim=-1
    for m in re.finditer(r,t):
        if m.start()<fim: continue
        s=t[max(0,m.start()-130):m.end()+170].replace('\n',' '); fim=m.end()+170; print('  -',s); k+=1
        if k>=int(n): break
