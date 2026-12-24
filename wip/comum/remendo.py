"""python3 remendo.py bNN: aplica as regras novas de remenda.py à emenda já feita de um bloco (bloco0.pkl), sem refazer a emenda inteira.
Depois: ./indigenas.sh && python3 gera_cidadesNN.py && ./faz.sh. O resultado é o mesmo de rodar emendaNN.py outra vez."""
import sys,os,re,pickle,unicodedata,shapely
from shapely.ops import unary_union
from shapely.geometry import Point,Polygon,MultiPolygon,box
os.chdir('/home/user/'+sys.argv[1]); sys.path[:0]=['/home/user/'+sys.argv[1],'/home/user']
s=open(f'emenda{sys.argv[1][1:]}.py').read(); T=lambda a,b: s[s.index(a):s.index(b,s.index(a))]
exec(re.search(r'^A,B1=[^;\n]*',s,re.M)[0]); exec(T('def junta(d):','def cola(')); exec(re.search(r'^def _p\(g\):.*$',s,re.M)[0])
from mundo import carrega_ne
NE_=dict(carrega_ne()); B,E=pickle.load(open('bloco0.pkl','rb'))
de31={v['nomes'][-1][2]:k for k,v in E.items() if k[:2]=='c-'}
exec(T('import remenda as _re_','# ---- terras sem limite combinado'))
_re_.sobras(B,E,A,B1)
pickle.dump((B,E),open('bloco.pkl','wb')); print(len(B),'formas',len(E),'entidades')
