"""Frases com data de tomada/libertação nos artigos (en) das cidades de pontos31.txt -> verif.json"""
import json,re,os,sys
sys.path.insert(0,'/home/user/b23')
os.chdir('/home/user/b31')
import importlib.util; src=open('lote.py').read().replace('from controle import M,pts','').split("if __name__")[0]; exec(src)
T={}
AL={'Saint Petersburg':'Leningrad','Volgograd':'Volgograd','Orël':'Oryol','Kholm':'Kholm, Kholmsky District, Novgorod Oblast','Kirov':'Kirov, Kaluga Oblast','Gagarin':'Gagarin, Smolensk Oblast','Vyaz’ma':'Vyazma','Donets’k':'Donetsk','Dnipropetrovs’k':'Dnipro'}
for l in open('pontos31.txt'):
    q=l.rstrip('\n').split('|')
    if len(q)<5: continue
    for x in q[4].split(';'):
        x=re.split('[@#]',x)[0]; T.setdefault(AL.get(x,x.replace('’','').replace('”','')),set()).add(q[0])
V=json.load(open('verif.json')) if os.path.exists('verif.json') else {}
L=[t for t in T if t not in V]; print(len(L),flush=True)
for i in range(0,len(L),25):
    d=api(prop='revisions',titles='|'.join(L[i:i+25]),rvprop='content',rvslots='main',redirects=1); q=d['query']; R={r['from']:r['to'] for k in('normalized','redirects') for r in q.get(k,[])}; P={p['title']:p for p in q['pages']}
    for t in L[i:i+25]:
        u=t
        for _ in range(3): u=R.get(u,u)
        p=P.get(u); c=p['revisions'][0]['slots']['main'].get('content','') if p and p.get('revisions') else ''
        c=re.sub(r'<ref[^>]*/>|<ref.*?</ref>|\{\{[^{}]*\}\}','',c,flags=re.S); c=re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',c)
        s=[z.strip() for z in re.split(r'(?<=[.])\s+|\n',c) if re.search(r'19(1[89]|2[0-5]|3\d|4[0-5])',z) and re.search(r'captur|occup|liberat|fell|retak|taken|took|seiz|recaptur|conquer|control|front',z)]
        V[t]=[u,s[:14]]
    json.dump(V,open('verif.json','w'),ensure_ascii=False); print(i,flush=True)
