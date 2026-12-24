"""python3 docbloco.py 59 60 1325 1300 [fim]: publica.sh e README.md do bloco novo a partir dos do bloco de origem (blocos de 25 anos; o último vai de 840 a 849)"""
import sys,re,datetime
a,b,ya,yb=map(int,sys.argv[1:5]); fa=ya+24 if ya!=840 else 849; fb=yb+24 if yb!=840 else 849; A,B=f'/home/user/b{a}/',f'/home/user/b{b}/'; seg=ya+25
N=dict(zip(range(59,80),'4.4a 4.4b 4.5a 4.5b 4.6a 4.6b 4.7a 4.7b 4.8a 4.8b 4.9a 4.9b 4.10a 4.10b 4.11a 4.11b 4.12a 4.12b 4.13a 4.13b 4.14'.split()))
M={str(ya):str(yb),str(fa):str(fb),str(seg):str(ya),str(a-1):str(a),str(a):str(b)}
tr=lambda s: re.sub(r'(?<!\d)(%s)(?!\d)'%'|'.join(M),lambda m:M[m[1]],s)
open(B+'publica.sh','w').write(tr(open(A+'publica.sh').read()))
s=open(A+'README.md').read(); i=s.index('Copie para uma pasta'); j=s.index('esta pasta por cima'); lista=s[i:j]; s=s[:i]+'@@'+s[j:]
s=tr(s).replace('@@',lista+f'`../bloco{ya}/`, '); s=re.sub(r'^# Bloco [^:]*:',f'# Bloco {N[b]}:',s)
s=re.sub(r'2026-\d\d-\d\d(-bloco-%d-)'%yb,datetime.date.today().isoformat()+r'\1',s); open(B+'README.md','w').write(s)
