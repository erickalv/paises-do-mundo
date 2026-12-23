"""copia os scripts de b49 (já depurados) para b50, trocando número e anos"""
import re,os
A,B='/home/user/b49/','/home/user/b50/'
M={'1575':'1550','1599':'1574','1600':'1575','1587':'1562','1617':'1599','1550-1599':'1500-1549'}
def tr(s):
    s=s.replace('para o bloco 1550-1599','para o bloco 1500-1549').replace('np.pi,49)','np.pi,@@)')
    s=re.sub(r'(?<!\d)(1575|1599|1600|1587|1617)(?!\d)',lambda m:M[m[1]],s)
    s=re.sub(r"'b48'\)",r"'b48','b49')",s) if "'b47','b48')" in s else s
    s=re.sub(r"'/home/user/b48/religiao48\.txt'\)","'/home/user/b48/religiao48.txt','RELIG49')",s)
    keep={}
    def k(m): keep[len(keep)]=m[0]; return f'\x02{len(keep)-1}\x03'
    s=re.sub(r"for p in \('b31'.*?\)|for a in \('/home/user/b38.*?\)",k,s)
    s=re.sub(r'(?<!\d)(48|49)(?=\D|$)',lambda m:{'48':'49','49':'50'}[m[1]],s)
    s=re.sub('\x02(\\d+)\x03',lambda m:keep[int(m[1])],s)
    return s.replace("B33+'religiao48.txt','religiao49.txt'","'/home/user/b48/religiao48.txt',B33+'religiao49.txt','religiao50.txt'").replace('@@','49').replace('3.10a','3.10b').replace("'RELIG49'","'/home/user/b49/religiao49.txt'")
F='emenda49.py indigenas49.py gera_cidades49.py licencas49.py vista49.py conf_fichas.py documenta.py finaliza.py monta49.py roda.py faz.sh prim.sh indigenas.sh publica.sh refaz.sh refaz2.sh refaz3.sh roda.sh emenda_confere.py'.split()
for f in F:
    g=f.replace('49','50'); s=tr(open(A+f).read()); s=s.replace("religiao49.txt','/home/user/b49/","religiao49.txt','/home/user/b49/"); open(B+g,'w').write(s); os.chmod(B+g,os.stat(A+f).st_mode)
