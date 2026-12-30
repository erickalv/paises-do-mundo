"""python3 regentes.py bNN [ANO1 ANO2]: territórios com nome de governante entre parênteses e os anos em que o app os mostra, lidos de bNN-hist2.json.
Para conferir com o reinado: nome herdado do bloco mais novo que ficou em anos de antes da posse (Magnus VII na Noruega de 1300) se corrige em nomesNN.py ou funda.txt."""
import json,re,sys,collections
P=sys.argv[1]; a0,a1=(list(map(int,sys.argv[2:4]))+[-9999,9999])[:2] if len(sys.argv)>3 else (-9999,9999)
G='João|Carlos|Lu[ií]s|Filipe|Henrique|Frederico|Roberto|Pedro|Afonso|Fernando|Eduardo|Ricardo|Guilherme|Alberto|Leopoldo|Ernesto|Otão|Otacar|Rodolfo|Conrado|Lotário|Hugo|Balduíno|Boemundo|Tancredo|Raimundo|Rogério|Reinaldo|Godofredo|Teobaldo|Estêvão|Bela|André|Géza|Coloman|Maximiliano|Magnus|Haakon|Érico|Erico|Birger|Canuto|Valdemar|Sverre|Harald|Olavo|Joana|Isabel|Maria|Catarina|Margarida|Matilde|Leonor|Ladislau|Casimiro|Boleslau|Mieszko|Segismundo|Venceslau|Constantino|Miguel|Teodoro|Manuel|Aleixo|Isaac|Andrônico|Basílio|Jorge|Eudes|Artur|Guigues|Humberto|Amadeu|Galeazzo|Mahaut|Leão|Levon|Yuri|Iuri|Vladimir|Iaroslav|Yaroslav|Mstislav|Roman|Daniel|Oleg|Vseslav|Timur|Shah|Ulugh|Khalil|Abu|Ibn|ibn|Jacqueline|Guido|Renato|Francisco|Jaime|Sancho|Garcia|Ramiro|Bermudo|Ordonho|Matias|Cristiano|Alexandre|Ivan|Dmitri|Vasili|Jogaila|Dragutin|Milutin|Uroš|Tomás|Pandolfo|Landolfo|Guaimar|Gisulfo|Berengário|Simeão|Samuel|Nur|Saladino|Zengi|Al-|al-|Mahmud|Malik|Alp|Ahmad|Ali|Muhammad'
R=re.compile(r'\((?:[^)]*[ ,])?(?:'+G+')'); N=collections.defaultdict(list)
for o in json.load(open(f'/home/user/{P}/{P}-hist2.json'))['u'].values():
    for q in o.get('n',[]): N[q[2]].append((q[0],q[1]))
for a,b,n in sorted((min(a for a,_ in v),max(b for _,b in v),n) for n,v in N.items() if R.search(n)):
    if a<=a1 and b>=a0: print(f'{a}-{b}|{n}')
