"""trechos de artigos já baixados: linhas 'artigo|regex' no stdin; python3 kx.py [n] [largura]"""
import re,os,sys
n=int((sys.argv+[4])[1]) if len(sys.argv)>1 else 3; w=int(sys.argv[2]) if len(sys.argv)>2 else 150
for l in sys.stdin:
    l=l.rstrip('\n')
    if not l: continue
    a,_,rx=l.partition('|'); f='wiki/'+a.replace('/','_')+'.txt'
    if not os.path.exists(f): print('##',a,'AUSENTE'); continue
    s=open(f).read(); s=re.sub(r'<ref[^>/]*/>|<ref.*?</ref>|\{\{(sfn|efn|cite)[^{}]*\}\}|<!--.*?-->','',s,flags=re.S|re.I); s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s); s=re.sub(r"\s+",' ',s)
    print('##',a); k=0; fim=-1
    for m in re.finditer(rx or '^',s):
        if m.start()<fim: continue
        fim=m.end()+w; print('  ·',s[max(0,m.start()-w//2):fim]); k+=1
        if k>=n: break
