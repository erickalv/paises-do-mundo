"""python3 nomesde.py d2.pkl ANO [PAÍS...]: nomes (e área) de cada país de hoje na divisão do ano"""
import pickle,sys
D=pickle.load(open(sys.argv[1],'rb')); D=D.get('D',D); y=int(sys.argv[2])
for a in sys.argv[3:] or D[y]:
    print(a,'; '.join(sorted({f"{n}" for n,g,*_ in D[y][a]})))
