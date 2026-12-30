"""python3 basegen.py pontosNN.txt ANO saida: as cidades de cada facção no primeiro ano do bloco seguinte"""
import collections,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from segue import SO_NO_BLOCO
G=collections.OrderedDict(); Y=int(sys.argv[2])
for l in open(sys.argv[1]):
    if l[0]=='#' or not l.strip(): continue
    r,cc,f,a,c=l.rstrip('\n').split('|')
    if any(int(p.split('-')[0])<=Y<=int(p.split('-')[-1]) for p in a.split()): G.setdefault((r,cc,f),[]).extend(x for x in c.split(';') if x.split('@')[0] not in SO_NO_BLOCO)
open(sys.argv[3],'w').write(''.join('|'.join(k)+'|'+';'.join(v)+'\n' for k,v in G.items() if v))
