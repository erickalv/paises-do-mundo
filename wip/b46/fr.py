"""frases de um artigo com o padrão: stdin 'artigo|regex|máx'"""
import re,sys,os
for l in sys.stdin:
    p=l.rstrip('\n').split('|'); m=int(p[-1]) if p[-1].isdigit() else 6; r='|'.join(p[1:-1] if p[-1].isdigit() else p[1:])
    f=f'wiki/{p[0]}.txt'
    if not os.path.exists(f): print('##',p[0],'AUSENTE'); continue
    t=open(f).read(); t=re.sub(r'<ref[^>]*/>|<ref.*?</ref>|\{\{[^{}]*\}\}','',t,flags=re.S); t=re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',t).replace("'''",'').replace("''",'')
    s=[x.strip() for x in re.split(r'(?<=[.!?])\s+|\n',t) if re.search(r,x)]; print('##',p[0]); [print('  -',x[:300]) for x in s[:m]]
