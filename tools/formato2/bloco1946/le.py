"""python3 le.py 'Título' 'regex' [n]: frases do artigo que casam"""
import json,re,sys
def limpa(s):
    s=re.sub(r'<ref[^>]*/>|<ref.*?</ref>|<!--.*?-->','',s,flags=re.S); s=re.sub(r'\[\[(?:File|Image):[^\n]*','',s)
    for _ in range(3): s=re.sub(r'\{\{convert\|([^|}]*)\|([^|}]*)[^}]*\}\}',r'\1 \2',s); s=re.sub(r'\{\{[^{}]*\}\}','',s)
    s=re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',s); return re.sub(r"'{2,}",'',s)
if __name__=='__main__':
    r=json.load(open('art/'+sys.argv[1]+'.json')); n=int(sys.argv[3]) if len(sys.argv)>3 else 12; k=0; print('##',r[2],r[0])
    for f in re.split(r'(?<=[.!?])\s+|\n+',limpa(r[3])):
        if re.search(sys.argv[2],f) and len(f)>30: print('-',f.strip()[:420]); k+=1
        if k>=n: break
