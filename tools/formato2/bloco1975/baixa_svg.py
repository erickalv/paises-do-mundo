"""Mapas vetoriais do Commons usados como fonte (CC BY-SA 4.0), um por vez e respeitando o tempo pedido pelo site"""
import sys,time,os,urllib.request,urllib.parse,urllib.error,hashlib
for t in sys.argv[1:]:
    n=t.replace(' ','_'); h=hashlib.md5(n.encode()).hexdigest(); f='svg/'+n
    if os.path.exists(f): continue
    u=f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/'+urllib.parse.quote(n)
    for _ in range(3):
        try: open(f,'wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'}),timeout=60).read()); print('ok',n,os.path.getsize(f)); time.sleep(5); break
        except urllib.error.HTTPError as e:
            w=int(e.headers.get('retry-after',30))+2; print(e.code,w,flush=True)
            if w>60: break
            time.sleep(w)
