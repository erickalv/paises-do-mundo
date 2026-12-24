import re,sys,collections
def L(p):
    h=None;S={}
    for l in open(p):
        m=re.match(r'cidades(\w*): (.*)',l)
        if m: h=m[1]; continue
        m=re.match(r'DIFERE (.+?) (\d+) esperado (.*?) \| veio (.*)',l)
        if m: S[(m[1],int(m[2]))]=(m[3],m[4].strip())
    return S
a,b=L(sys.argv[1]),L(sys.argv[2]); y0=int(sys.argv[3]); O=collections.OrderedDict()
for k in sorted(b):
    if k[1]>=y0 and (k not in a or a[k][1]!=b[k][1]): O.setdefault((k[0],b[k][1][:50],b[k][0][:25]),[]).append(k[1])
print(len(O))
for k,v in O.items(): print(k[0],v[0],'-',v[-1],k[2],'->',k[1])
