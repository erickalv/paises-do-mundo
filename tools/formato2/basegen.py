"""python3 basegen.py pontosNN.txt ANO saida: as cidades de cada facção no primeiro ano do bloco seguinte"""
import collections,sys
G=collections.OrderedDict(); Y=int(sys.argv[2])
for l in open(sys.argv[1]):
    if l[0]=='#' or not l.strip(): continue
    r,cc,f,a,c=l.rstrip('\n').split('|')
    if any(int(p.split('-')[0])<=Y<=int(p.split('-')[-1]) for p in a.split()): G.setdefault((r,cc,f),[]).append(c)
open(sys.argv[3],'w').write(''.join('|'.join(k)+'|'+';'.join(v)+'\n' for k,v in G.items()))
