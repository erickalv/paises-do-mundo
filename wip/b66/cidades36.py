"""Prova do bloco 1800-1814: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades36.py [b36-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b36-formas.json')); S=[s for s in S if s['y0']<=1814]
for s in S: s['b']=[(min(q[0] for q in p[0])-20,min(q[1] for q in p[0])-20,max(q[0] for q in p[0])+20,max(q[1] for q in p[0])+20) for p in s['p']]
import pickle; E=pickle.load(open('bloco.pkl','rb'))[1]; V={}
def nome(s,y): return next(n for a,b,n in E[s['e']]['nomes'] if a<=y<=b)
def quem(lo,la,y):
    r=p_=None; x,z=lo*100,la*100
    for s in S:
        if s['y0']<=y<=s['y1'] and any(b[0]<x<b[2] and b[1]<z<b[3] for b in s['b']):
            d=min(shape({'type':'Polygon','coordinates':p}).buffer(0).distance(Point(x,z)) for p in s['p'])
            if d==0: r=nome(s,y)
            elif d<1.5: p_=nome(s,y)
    r=r or p_   # a forma que contém o ponto; na falta dela, uma a menos de 1,5 km (porto na linha da costa)
    if r: return r
    if y not in V: V[y]=comp.atual(y)
    A,u=V[y]; i=int((90-la)*10); j=int((lo+180)*10)
    for d in((0,0),(0,1),(1,0),(0,-1),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)):
        k=A[i+d[0],j+d[1]]
        if k: return '*'+str(u[k-1][0])
    return '-'
# cidade lon lat | ano: começo do nome esperado (várias possibilidades com /)
T='''Paris 2.35 48.86|1800 República Francesa;1804 Império Francês;1813 Império Francês;1814 Reino da França
Bastia 9.45 42.7|1800 República Francesa;1810 Império Francês
Nice 7.26 43.7|1800 República Francesa;1810 Império Francês;1814 Reino da Sardenha
Chambéry 5.92 45.57|1800 República Francesa;1810 Império Francês;1814 Reino da França
Turim 7.68 45.07|1800 República Subalpina;1801 República Subalpina;1802 República Francesa;1810 Império Francês;1814 Reino da Sardenha
Gênova 8.93 44.41|1800 República Lígure;1804 República Lígure;1805 Império Francês;1814 República Genovesa
Milão 9.19 45.46|1800 República Cisalpina;1801 República Cisalpina;1802 República Italiana;1805 Reino da Itália;1813 Reino da Itália;1814 Império Austríaco
Módena 10.93 44.65|1800 República Cisalpina;1810 Reino da Itália;1814 Ducado de Módena
Veneza 12.33 45.44|1800 Monarquia de Hab;1804 Império Austríaco;1805 Vêneto (ocup;1806 Reino da Itália;1813 Reino da Itália;1814 Império Austríaco
Verona 10.99 45.44|1801 Monarquia de Hab/República Cis;1806 Reino da Itália;1813 Reino da Itália;1814 Império Austríaco
Udine 13.24 46.06|1800 Monarquia de Hab;1806 Reino da Itália;1813 Vêneto e Tren;1814 Império Austríaco
Florença 11.25 43.77|1800 Grão-Ducado da Toscana (ocup;1801 Reino da Etrúria;1806 Reino da Etrúria;1807 Toscana (adm;1808 Império Francês;1814 Grão-Ducado da Toscana
Livorno 10.31 43.55|1802 Reino da Etrúria;1810 Império Francês
Piombino 10.55 42.93|1800 Principado de Piom;1805 Principado de Lucca;1813 Principado de Lucca
Portoferraio 10.33 42.81|1806 Império Francês;1814 Principado de Elba
Lucca 10.5 43.84|1802 República de Lucca;1805 Principado de Lucca;1813 Principado de Lucca
Parma 10.33 44.8|1800 Ducado de Parma;1801 Ducado de Parma;1802 Parma e;1807 Parma e;1808 Império Francês;1814 Ducado de Parma (adm
Bolonha 11.34 44.49|1800 República Cisalpina;1802 República Italiana;1805 Reino da Itália;1813 Reino da Itália/Legações;1814 Legações
Ancona 13.51 43.61|1801 Estados Papais;1807 Estados Papais;1808 Reino da Itália;1814 Marcas
Roma 12.48 41.89|1800 Estados Papais;1807 Estados Papais;1808 Estados Papais (ocup;1809 Império Francês;1813 Império Francês;1814 Estados Papais
Benevento 14.78 41.13|1805 Estados Papais;1806 Principado de Benevento;1813 Principado de Benevento
Pontecorvo 13.67 41.46|1805 Estados Papais;1806 Principado de Pontecorvo;1813 Principado de Pontecorvo
Nápoles 14.27 40.85|1800 Reino de Náp;1805 Reino de Náp;1806 Reino de Nápoles (José;1808 Reino de Nápoles (Joa;1814 Reino de Nápoles (Joa
Palermo 13.36 38.12|1800 Reino da Sic;1806 Reino da Sicília;1814 Reino da Sicília
Cagliari 9.11 39.22|1800 Reino da Sardenha;1810 Reino da Sardenha
La_Valletta 14.51 35.9|1800 Malta;1813 Malta/Reino Unido
Berna 7.45 46.95|1800 República Helvética;1802 República Helvética;1803 Suíça/Confederação;1814 Suíça
Genebra 6.14 46.2|1800 República Francesa;1810 Império Francês;1813 República de Genebra;1814 Suíça
Sion 7.36 46.23|1800 República Helvética;1802 República do Valais/Valais;1809 República do Valais/Valais;1810 Império Francês;1813 Valais (ocup;1814 Suíça
Neuchâtel 6.93 46.99|1800 Principado de Neu;1805 Principado de Neuchâtel (P;1806 Principado de Neuchâtel (mar;1813 Principado de Neuchâtel (mar;1814 Suíça
Viena 16.37 48.21|1800 Monarquia de Hab;1804 Império Austríaco;1814 Império Austríaco
Salzburgo 13.04 47.8|1800 Principado-Arce;1803 Eleitorado de Salz;1805 Império Austríaco/Eleitorado de Salz;1806 Império Austríaco;1809 Salzburgo e;1810 Reino da Baviera;1814 Reino da Baviera
Innsbruck 11.4 47.27|1800 Monarquia de Hab;1805 Tirol;1806 Reino da Baviera;1813 Reino da Baviera;1814 Império Austríaco
Trento 11.12 46.07|1800 Príncipe-Bispado de Trento;1803 Monarquia de Hab/Príncipe;1806 Reino da Baviera;1810 Reino da Itália;1813 Vêneto e Tren;1814 Império Austríaco
Trieste 13.77 45.65|1800 Monarquia de Hab;1809 Províncias Ilírias;1813 Províncias Ilírias (ocup;1814 Império Austríaco
Liubliana 14.5 46.05|1808 Império Austríaco;1809 Províncias Ilírias;1812 Províncias Ilírias;1814 Império Austríaco
Zadar 15.23 44.12|1800 Monarquia de Hab;1806 Reino da Itália;1809 Províncias Ilírias;1814 Império Austríaco
Split 16.44 43.51|1804 Império Austríaco;1806 Reino da Itália;1810 Províncias Ilírias;1814 Império Austríaco
Dubrovnik 18.09 42.65|1800 República de Ragusa;1805 República de Ragusa;1806 República de Ragusa (ocup;1808 Reino da Itália/Império Francês/Província;1810 Províncias Ilírias;1813 Ragusa;1814 Império Austríaco
Kotor 18.77 42.42|1800 Monarquia de Hab;1806 Boca de Kotor (ocup;1808 Reino da Itália/Império Francês;1810 Províncias Ilírias;1813 Boca de Kotor (união;1814 Império Austríaco
Praga 14.42 50.09|1800 Monarquia de Hab;1804 Império Austríaco
Budapeste 19.05 47.5|1800 Monarquia de Hab;1804 Império Austríaco
Cracóvia 19.94 50.06|1800 Monarquia de Hab;1808 Império Austríaco;1809 Ducado de Varsóvia;1813 Ducado de Varsóvia (ocup;1814 Ducado de Varsóvia (ocup
Lviv 24.03 49.84|1800 Monarquia de Hab;1809 Império Austríaco
Ternopil 25.59 49.55|1808 Império Austríaco;1809 Império Aus;1810 Império Russo;1814 Império Russo
Lublin 22.57 51.25|1800 Monarquia de Hab;1809 Ducado de Varsóvia;1814 Ducado de Varsóvia (ocup
Varsóvia 21.01 52.23|1800 Reino da Prússia;1807 Ducado de Varsóvia;1812 Ducado de Varsóvia;1813 Ducado de Varsóvia (ocup
Poznań 16.93 52.41|1805 Reino da Prússia;1807 Ducado de Varsóvia;1814 Ducado de Varsóvia (ocup
Białystok 23.16 53.13|1800 Reino da Prússia;1807 Império Russo;1814 Império Russo
Toruń 18.6 53.01|1806 Reino da Prússia/Prússia (;1807 Ducado de Varsóvia
Gdańsk 18.65 54.35|1800 Reino da Prússia;1806 Reino da Prússia;1807 Cidade Livre;1813 Cidade Livre;1814 Reino da Prússia
Königsberg 20.51 54.71|1800 Reino da Prússia;1807 Reino da Prússia;1812 Reino da Prússia
Berlim 13.4 52.52|1800 Reino da Prússia;1806 Prússia (ocup;1807 Prússia (ocup;1808 Reino da Prússia;1814 Reino da Prússia
Breslau 17.03 51.11|1805 Reino da Prússia;1809 Reino da Prússia
Szczecin 14.55 53.43|1805 Reino da Prússia;1807 Prússia (ocup;1808 Stettin;1812 Stettin;1813 Reino da Prússia
Colônia 6.96 50.94|1800 República Francesa;1810 Império Francês;1814 Baixo e Médio
Mainz 8.27 50.0|1800 República Francesa;1810 Império Francês
Hanôver 9.73 52.37|1800 Eleitorado de Han;1803 Eleitorado de Hanôver (ocup;1805 Eleitorado de Han/Reino da Pr;1806 Hanôver (ocup;1810 Reino da Vest;1813 Eleitorado de Hanôver (rest;1814 Reino de Han
Osnabrück 8.05 52.28|1800 Principado-Bispado de Osn;1802 Eleitorado de Han;1807 Reino da Vest;1811 Império Francês;1814 Reino de Han
Hildesheim 9.95 52.15|1800 Principado-Bispado de Hil;1802 Reino da Prússia;1807 Reino da Vest;1814 Reino de Han
Paderborn 8.75 51.72|1801 Principado-Bispado de Pad;1802 Reino da Prússia;1807 Reino da Vest;1814 Reino da Prússia/Vestfália (gov
Münster 7.63 51.96|1801 Principado-Bispado de Mün;1802 Reino da Prússia;1808 Grão-Ducado de Berg;1811 Império Francês;1813 Reino da Pr
Düsseldorf 6.78 51.22|1800 Ducado de Berg;1805 Ducado de Berg;1806 Grão-Ducado de Berg;1812 Grão-Ducado de Berg;1813 Berg (gov;1814 Berg (gov
Meppen 7.29 52.69|1801 Principado-Bispado de Mün;1803 Ducado de Arenberg;1809 Ducado de Arenberg;1811 Império Francês
Brunsvique 10.52 52.27|1800 Principado de Bruns;1806 Ducado de Brunsvique (ocup;1807 Reino da Vest;1812 Reino da Vest;1813 Ducado de Bruns
Magdeburgo 11.63 52.13|1800 Reino da Prússia;1807 Reino da Vest;1812 Reino da Vest;1813 Magdeburgo;1814 Reino da Prússia
Kassel 9.48 51.32|1800 Landgraviato de Hesse-Kassel/Landgraviado de Hesse-Kassel;1803 Eleitorado de Hesse;1806 Eleitorado de Hesse (ocup;1807 Reino da Vest;1813 Eleitorado de Hesse
Fulda 9.68 50.55|1801 Principado-Bispado de Fulda;1802 Principado de Nassau-Orange;1806 Fulda;1809 Fulda;1810 Grão-Ducado de Frank;1813 Frankfurt (gov
Frankfurt 8.68 50.11|1805 Cidade Livre/Estados menores;1806 Estados do prín;1810 Grão-Ducado de Frank;1813 Frankfurt (gov;1814 Frankfurt (gov/Cidade Livre
Aschaffenburg 9.15 49.97|1800 Eleitorado de Mog;1803 Principado de Aschaff;1806 Estados do prín;1810 Grão-Ducado de Frank;1814 Reino da Bav
Erfurt 11.03 50.98|1800 Eleitorado de Mog;1802 Reino da Prússia;1806 Erfurt (ocup;1807 Reino da Prússia/Erfurt;1810 Erfurt (dom;1813 Erfurt;1814 Reino da Prússia
Würzburg 9.93 49.79|1800 Principado-Bispado de Würz;1803 Eleitorado da Bav;1806 Grão-Ducado de Würz;1813 Grão-Ducado de Würz;1814 Reino da Bav
Bamberg 10.89 49.89|1801 Principado-Bispado de Bam;1802 Eleitorado da Bav;1806 Reino da Bav
Bayreuth 11.58 49.94|1800 Reino da Prússia;1806 Bayreuth;1809 Bayreuth;1810 Reino da Bav
Ansbach 10.57 49.3|1800 Reino da Prússia;1806 Reino da Bav
Nuremberg 11.08 49.45|1800 Cidade Livre Imp;1805 Cidade Livre Imp;1806 Reino da Bav
Augsburgo 10.9 48.37|1800 Principado-Bispado de Aug/Estados menores/Eleitorado da Bav;1806 Reino da Bav
Ulm 9.99 48.4|1801 Cidade Livre Imp;1802 Eleitorado da Bav;1809 Reino da Bav;1810 Reino de Würt
Ratisbona 12.1 49.02|1803 Principado de Aschaff;1806 Estados do prín;1809 Estados do prín;1810 Reino da Bav
Passau 13.43 48.59|1800 Principado-Bispado de Pass;1803 Eleitorado da Bav;1806 Reino da Bav
Eichstätt 11.18 48.89|1801 Principado-Bispado de Eich;1803 Eleitorado de Salz;1806 Reino da Bav
Munique 11.58 48.14|1800 Eleitorado da Bav;1805 Eleitorado da Bav;1806 Reino da Bav
Stuttgart 9.18 48.78|1800 Ducado de Würt;1803 Eleitorado de Würt;1806 Reino de Würt
Mergentheim 9.77 49.49|1800 Ordem;1805 Ordem;1809 Reino de Würt
Karlsruhe 8.4 49.01|1800 Margraviato de Baden;1803 Eleitorado de Baden;1806 Grão-Ducado de Baden
Friburgo 7.85 47.99|1800 Monarquia de Hab;1803 Breisgau;1806 Grão-Ducado de Baden
Constança 9.17 47.68|1800 Monarquia de Hab;1804 Império Austríaco;1806 Grão-Ducado de Baden
Donaueschingen 8.5 47.95|1800 Principado de Fürs;1805 Principado de Fürs;1806 Grão-Ducado de Baden
Dresden 13.74 51.05|1800 Eleitorado da Sax;1806 Reino da Sax;1813 Saxônia (adm;1814 Saxônia (adm
Leipzig 12.37 51.34|1805 Eleitorado da Sax;1807 Reino da Sax;1813 Saxônia (administração rus;1814 Saxônia (administração pru
Weimar 11.33 50.98|1800 Ducado de Saxe-Weimar;1814 Ducado de Saxe-Weimar
Gota 10.7 50.95|1800 Ducado de Saxe-Gota;1810 Ducado de Saxe-Gota
Dessau 12.24 51.83|1800 Principado de Anhalt;1810 Ducado de Anhalt
Hamburgo 10.0 53.55|1800 Cidade Livre;1806 Hamburgo (ocup;1809 Hamburgo (ocup;1810 Império Francês;1812 Império Francês;1813 Hamburgo (guar;1814 Cidade Livre
Bremen 8.81 53.08|1800 Cidade Livre;1806 Bremen (ocup;1810 Império Francês;1813 Cidade Livre
Lübeck 10.69 53.87|1805 Cidade Livre;1807 Lübeck (ocup;1811 Império Francês;1813 Cidade Livre
Oldemburgo 8.21 53.14|1800 Ducado de Old;1806 Ducado de Oldemburgo (ocup;1808 Ducado de Old;1810 Império Francês;1812 Império Francês;1813 Ducado de Oldemburgo (res
Jever 7.9 53.57|1800 Jever;1806 Jever;1807 Reino da Hol;1810 Império Francês
Emden 7.21 53.37|1800 Reino da Prússia;1806 Prússia (ocup;1807 Reino da Hol;1810 Império Francês;1814 Reino da Pr/Reino de Han
Schwerin 11.41 53.63|1800 Ducado de Meck;1806 Ducado de Mecklemburgo-Schwerin (ocup;1807 Ducado de Meck
Wismar 11.46 53.89|1800 Wismar;1803 Ducado de Meck
Stralsund 13.09 54.31|1800 Pomerânia Su;1807 Pomerânia Sueca (ocup;1810 Pomerânia Su;1812 Pomerânia Sueca (ocup;1814 Pomerânia Su
Kiel 10.13 54.32|1800 Ducado de Hol;1814 Ducado de Hol
Copenhague 12.57 55.68|1800 Dinamarca-Nor;1813 Dinamarca-Nor;1814 Dinamarca
Oslo 10.75 59.91|1800 Dinamarca-Nor;1814 Reino da Nor/Noruega
Bergen 5.32 60.39|1810 Dinamarca-Nor;1814 Reino da Nor/Noruega
Reykjavik -21.9 64.13|1800 Islândia
Estocolmo 18.07 59.33|1800 Suécia;1814 Suécia
Helsinque 24.94 60.17|1800 Suécia;1808 Finlândia (ocup;1809 Grão-Ducado da Fin
Turku 22.27 60.45|1807 Suécia;1808 Finlândia (ocup;1810 Grão-Ducado da Fin
Amsterdã 4.9 52.37|1800 República Bat;1806 Reino da Hol;1809 Reino da Hol;1810 Império Francês;1812 Império Francês;1813 Principado Sob;1814 Principado Sob/Reino Unido dos
Bruxelas 4.35 50.85|1800 República Francesa;1813 Império Francês;1814 Bélgica
Antuérpia 4.4 51.22|1804 Império Francês;1814 Bélgica
Londres -0.12 51.5|1800 Reino da Grã;1801 Reino Unido;1814 Reino Unido
Dublin -6.26 53.35|1800 Reino da Irl;1801 Reino Unido
Madri -3.7 40.42|1800 Espanha;1808 Espanha (José;1811 Espanha (José;1812 Espanha (José;1813 Espanha (Guerra;1814 Espanha
Barcelona 2.17 41.39|1807 Espanha;1808 Espanha (José;1812 Espanha (José;1813 Espanha (José;1814 Espanha
Sevilha -5.98 37.39|1808 Espanha (Guerra;1809 Espanha (Guerra;1810 Espanha (José;1811 Espanha (José;1812 Espanha (Guerra
Cádis -6.27 36.51|1808 Espanha (Guerra;1810 Espanha (Guerra;1812 Espanha (Guerra
Granada -3.6 37.18|1809 Espanha (Guerra;1810 Espanha (José;1812 Espanha (Guerra
Valência -0.38 39.47|1809 Espanha (Guerra;1811 Espanha (Guerra;1812 Espanha (José;1813 Espanha (Guerra
Saragoça -0.88 41.65|1808 Espanha (Guerra;1809 Espanha (José;1812 Espanha (José;1813 Espanha (Guerra
Badajoz -6.97 38.88|1810 Espanha (Guerra;1811 Espanha (José;1812 Espanha (Guerra
Corunha -8.4 43.36|1808 Espanha (Guerra;1809 Espanha (Guerra
Palma 2.65 39.57|1808 Espanha (Guerra;1811 Espanha (Guerra
Lisboa -9.14 38.72|1800 Reino de Port;1807 Portugal (ocup;1808 Reino de Port;1810 Reino de Port;1814 Reino de Port
Porto -8.61 41.15|1807 Portugal (ocup/Reino;1808 Reino de Port;1809 Reino de Port
Funchal -16.91 32.65|1800 Madeira/Reino de Port;1801 Madeira (ocup;1805 Madeira/Reino de Port;1807 Madeira (ocup
Corfu 19.85 39.62|1800 República Sep;1806 República Sep;1807 Ilhas Jônicas (F;1813 Ilhas Jônicas (F;1814 Ilhas Jônicas (ocup
Zante 20.9 37.79|1802 República Sep;1808 Ilhas Jônicas (F;1809 Ilhas Jônicas (ocup;1814 Ilhas Jônicas (ocup
Leucas 20.71 38.83|1809 Ilhas Jônicas (F;1810 Ilhas Jônicas (ocup
Atenas 23.73 37.98|1800 Império Oto;1814 Império Oto
Janina 20.85 39.66|1800 Paxalato de Jan;1814 Paxalato de Jan
Belgrado 20.46 44.81|1800 Império Oto;1805 Império Oto/Sérvia;1806 Sérvia;1812 Sérvia;1813 Império Oto
Vidin 22.87 43.99|1800 Vidin;1806 Vidin;1807 Império Oto
Ruse 25.97 43.85|1808 Império Oto;1810 Dobruja;1811 Dobruja/Império Oto;1812 Império Oto
Sófia 23.32 42.7|1810 Império Oto
Cetinje 18.92 42.39|1800 Príncipe-Bispado de Mon
Bucareste 26.1 44.43|1800 Principado da Val;1806 Principado da Valáquia (ocup;1811 Principado da Valáquia (ocup;1812 Principado da Val
Iași 27.59 47.16|1805 Principado da Mol;1806 Principado da Moldávia (ocup;1812 Principado da Mol
Chişinău 28.86 47.01|1805 Principado da Mol;1809 Principado da Moldávia (ocup;1812 Império Russo
Khotyn 26.49 48.51|1805 Império Oto;1807 Budjak;1812 Império Russo
Akkerman 30.35 46.19|1805 Império Oto;1808 Budjak;1812 Império Russo
Istambul 28.98 41.01|1800 Império Oto;1814 Império Oto
Moscou 37.62 55.75|1800 Império Russo;1812 Império Russo
Kiev 30.52 50.45|1800 Império Russo
Riga 24.11 56.95|1812 Império Russo
Odessa 30.73 46.48|1800 Império Russo
Vilnius 25.28 54.69|1800 Império Russo;1812 Império Russo
Tbilisi 44.8 41.72|1800 Reino de Kart;1801 Império Russo;1814 Império Russo
Kutaisi 42.7 42.25|1800 Reino de Ime;1804 Reino de Imereti (vas;1810 Império Russo
Zugdidi 41.87 42.51|1800 Principado da Min;1803 Principado da Min;1814 Principado da Min
Ozurgeti 42.0 41.92|1800 Principado da Gú;1810 Principado da Gú
Sukhumi 41.02 43.0|1800 Principado da Abe;1810 Principado da Abe
Poti 41.67 42.14|1800 Império Oto;1809 Poti;1812 Império Oto
Anapa 37.32 44.89|1805 Império Oto;1809 Anapa;1812 Império Oto
Akhaltsikhe 42.98 41.64|1800 Império Oto;1814 Império Oto
Ganja 46.36 40.68|1800 Canatos do Az;1804 Império Russo/Canatos do Azerbaijão (disp;1814 Império Russo
Zaqatala 46.64 41.63|1800 Comunidades;1803 Império Russo
Baku 49.87 40.41|1800 Canatos do Az;1806 Canatos do Azerbaijão (disp/Império Russo;1813 Império Russo
Derbent 48.29 42.06|1800 Canatos do Az/Cáucaso/Chechênia;1814 Império Russo/Chechênia
Erivã 44.51 40.18|1800 Canatos de Er;1814 Canatos de Er
Tabriz 46.29 38.08|1800 Pérsia
Teerã 51.42 35.69|1800 Pérsia;1814 Pérsia
Mashhad 59.6 36.3|1800 Mashhad;1802 Mashhad;1803 Pérsia
Oremburgo 55.1 51.77|1800 Império Russo
Bagdá 44.37 33.31|1800 Iraque;1814 Iraque
Baçorá 47.78 30.5|1805 Iraque
Damasco 36.29 33.51|1800 Império Oto;1810 Império Oto
Jerusalém 35.23 31.78|1800 Império Oto
Meca 39.82 21.42|1800 Xerifado de Meca (Imp;1803 Xerifado de Meca (vas;1812 Xerifado de Meca (vas;1813 Egito
Medina 39.61 24.47|1804 Xerifado/Império Oto;1805 Xerifado de Meca (vas;1811 Xerifado de Meca (vas;1812 Egito
Riade 46.71 24.65|1800 Emirado de Dir;1814 Emirado de Dir
Hofuf 49.59 25.38|1800 Emirado de Dir;1810 Emirado de Dir
Abha 42.5 18.22|1800 Asir/Império/Povos/Tribos/Emirado/Xarif;1805 Asir (vas;1814 Asir (vas
Saná 44.21 15.35|1800 Imamato
Áden 45.03 12.8|1800 Sultanatos do Sul
Mascate 58.4 23.6|1800 Mascate;1814 Mascate
Gwadar 62.33 25.12|1800 Mascate/Gwadar;1814 Mascate/Gwadar
Cairo 31.24 30.04|1800 Egito (ocup;1801 Egito;1814 Egito
Alexandria 29.9 31.2|1800 Egito (ocup;1801 Egito
Minya 30.75 28.1|1800 Egito (ocup/Alto Egito;1802 Alto Egito;1812 Egito
Assuã 32.9 24.09|1800 Alto Egito (Mur;1805 Alto Egito (mam;1812 Egito
Cabul 69.17 34.53|1800 Império Durr;1814 Império Durr
Kandahar 65.7 31.61|1800 Império Durr
Herat 62.2 34.35|1800 Império Durr/Emirado de Her;1814 Império Durr/Emirado de Her
Peshawar 71.56 34.01|1800 Império Durr;1814 Império Durr
Attock 72.24 33.77|1810 Império Durr;1813 Império Sikh;1814 Império Sikh
Srinagar 74.8 34.08|1800 Império Durr;1814 Império Durr
Leh 77.58 34.16|1800 Reino de Lad
Lahore 74.34 31.55|1800 Império Sikh;1814 Império Sikh
Kasur 74.45 31.12|1800 Nababado de Kasur;1807 Império Sikh
Multan 71.47 30.2|1800 Nababado de Mul;1814 Nababado de Mul
Bahawalpur 71.68 29.4|1800 Nababado de Bah
Hyderabad-Sind 68.37 25.39|1800 Amirados
Patiala 76.39 30.34|1800 Estados sikhs;1809 Índia
Hansi 75.96 29.1|1800 Hansi;1801 Confederação Mar;1803 Índia
Délhi 77.23 28.65|1800 Império Mog/Confederação Mar;1803 Império Mog/Índia
Agra 78.01 27.18|1800 Confederação Mar;1802 Confederação Mar;1803 Índia
Jaipur 75.79 26.91|1800 Reinos raj;1814 Reinos raj
Jodhpur 73.02 26.29|1800 Reinos raj
Pune 73.86 18.52|1800 Confederação Mar;1814 Confederação Mar
Nagpur 79.09 21.15|1800 Confederação Mar;1814 Confederação Mar
Baroda 73.18 22.31|1800 Confederação Mar
Cuttack 85.88 20.46|1800 Confederação Mar;1803 Índia;1814 Índia
Bhuj 69.67 23.25|1800 Reino de Kutch;1814 Reino de Kutch
Lucknow 80.95 26.85|1800 Awadh;1814 Awadh
Almora 79.66 29.6|1800 Nepal/Garhwal;1814 Nepal
Srinagar_Garhwal 78.78 30.22|1800 Reino de Gar;1804 Nepal;1813 Nepal
Katmandu 85.32 27.71|1800 Nepal;1814 Nepal
Calcutá 88.36 22.57|1800 Índia
Hyderabad_Decão 78.47 17.38|1800 Índia
Mysore 76.64 12.3|1800 Índia
Arcot 79.33 12.9|1800 Nababado do Car;1801 Índia
Colombo 79.86 6.93|1800 Ceilão;1814 Ceilão
Kandy 80.64 7.29|1800 Reino de Kandy;1814 Reino de Kandy
Guwahati 91.75 26.18|1800 Reino Ahom
Imphal 93.94 24.81|1800 Reino de Man
Mandalay 96.08 21.97|1800 Reino da Bir
Rangum 96.16 16.8|1800 Reino da Bir
Bangcoc 100.5 13.75|1800 Sião
Chiang_Mai 98.98 18.79|1800 Sião/Lan
Vientiane 102.6 17.97|1800 Reino de Vien
Phnom_Penh 104.92 11.56|1800 Reino do Cam
Hanói 105.85 21.03|1800 Vietnã (din;1801 Vietnã (din;1802 Vietnã/Império
Huế 107.58 16.46|1800 Vietnã (din;1801 Cochinchina;1802 Vietnã
Saigon 106.7 10.78|1800 Cochinchina;1802 Vietnã
Quy_Nhon 109.22 13.78|1802 Vietnã
Penang 100.33 5.41|1800 Penang
Malaca 102.25 2.2|1800 Malaca;1814 Malaca
Jacarta 106.85 -6.2|1800 Índias Orientais Hol;1806 Índias Orientais Holandesas (Rein;1810 Índias Orientais Holandesas (Imp;1811 Índias Orientais Holandesas (ocup;1814 Índias Orientais Holandesas (ocup
Makassar 119.42 -5.14|1808 Índias Orientais Holandesas (Rein;1812 Índias Orientais Holandesas (ocup
Palembang 104.75 -2.98|1800 Sultanato de Pal
Bengkulu 102.26 -3.8|1800 Bencoolen
Pagaruyung 100.62 -0.47|1800 Reino de Pag;1810 Reino de Pag/Minang
Bonjol 100.22 0.0|1810 Minang/Reino de Pag
Banda_Aceh 95.32 5.55|1800 Sultanato de Aceh
Kuching 110.34 1.55|1800 Brunei
Manila 120.98 14.6|1800 Filipinas
Pequim 116.4 39.9|1800 Império Qing
Lhasa 91.1 29.65|1800 Império Qing
Kashgar 75.99 39.47|1800 Império Qing
Ulan_Bator 106.92 47.92|1814 Império Qing
Tashkent 69.24 41.3|1800 Estado de Tash;1807 Estado de Tash;1810 Canato de Kok
Bucara 64.42 39.77|1800 Emirado de Buk
Khiva 60.36 41.38|1800 Canato de Khi
Tóquio 139.69 35.69|1800 Japão
Seul 126.98 37.57|1800 Reino de Jos
Naha 127.68 26.21|1800 Reino de Ryu
Argel 3.06 36.75|1800 Regência
Fez -5.0 34.03|1800 Marrocos
Túnis 10.17 36.8|1800 Beilhique
Trípoli-LY 13.19 32.89|1800 Paxalato de Trí
Murzuq 13.92 25.92|1800 Fezzan;1810 Fezzan;1812 Paxalato de Trí
Dongola 30.48 19.17|1800 Shaigiya/Sultanato Funje/Dongola;1812 Dongola
Sennar 33.57 13.55|1800 Sultanato Funje
El_Obeid 30.22 13.18|1800 Sultanato de Darfur
Gondar 37.46 12.6|1800 Abissínia
Mombaça 39.67 -4.05|1800 Mombaça
Zanzibar 39.2 -6.16|1800 Mascate
Luanda 13.23 -8.84|1800 Angola
Sokoto 5.24 13.06|1800 Estados hau;1803 Estados hau;1805 Califado/Estados hau;1809 Califado
Zaria 7.7 11.07|1803 Estados hau;1805 Califado
Kano 8.52 12.0|1805 Estados hau;1807 Califado
Bida 6.01 9.08|1800 Reino Nupe;1814 Reino Nupe
Agadez 7.99 16.97|1800 Tuaregues/Sultanato
Kumasi -1.62 6.69|1800 Império Ax;1814 Império Ax
Cape_Coast -1.25 5.1|1800 Confederação Fante/Costa;1807 Costa/Império Ax;1814 Costa/Império Ax
Abomé 1.99 7.18|1800 Reino do Dao
Freetown -13.23 8.48|1800 Serra Leoa;1808 Serra Leoa;1814 Serra Leoa
Cidade_do_Cabo 18.42 -33.92|1800 Colônia do Cabo (ocup;1803 Colônia do Cabo (Rep;1805 Colônia do Cabo (Rep;1806 Colônia do Cabo (ocup;1813 Colônia do Cabo (ocup;1814 Colônia do Cabo
Antananarivo 47.52 -18.91|1800 Reino/Reinos
Port_Louis 57.5 -20.16|1800 Maurício (Il;1809 Maurício (Il;1810 Maurício (ocup;1814 Maurício
Saint-Denis 55.45 -20.88|1800 Reunião
Washington -77.04 38.9|1800 Estados Unidos;1811 Estados Unidos;1812 Estados Unidos (Guerra
Cincinnati -84.51 39.1|1800 Estados Unidos
Vincennes -87.53 38.68|1800 Estados Unidos/Kaskaskias/Miamis;1810 Estados Unidos
Detroit -83.05 42.33|1800 Estados Unidos;1812 Território de Mich;1813 Estados Unidos
Mackinac -84.62 45.85|1811 Ojíb;1812 Mackinac;1814 Mackinac
Prairie_du_Chien -91.14 43.05|1814 Prairie
Bangor-ME -68.77 44.8|1813 Estados Unidos;1814 Leste do Maine
Windsor-ON -82.9 42.25|1812 Alto Canadá;1813 Oeste do Alto;1814 Oeste do Alto
Chattanooga -85.31 35.05|1800 Nação Che;1814 Nação Che
Jackson -90.18 32.3|1800 Nação Choctaw
Tupelo -88.7 34.26|1800 Nação Chickasaw
Montgomery -86.3 32.38|1800 Nação Creek;1814 Estados Unidos (G
Tuscaloosa -87.57 33.21|1800 Nação Creek/Nação Choctaw
St_Augustine -81.31 29.89|1800 Flórida;1812 Flórida
Mobile -88.04 30.69|1800 Flórida;1811 Flórida;1812 Flórida/Estados Unidos;1813 Estados Unidos (G
Baton_Rouge -91.15 30.45|1800 Flórida;1809 Flórida;1810 Estados Unidos
Nova_Orleans -90.07 29.95|1800 Luisiana;1802 Luisiana;1803 Estados Unidos
St_Louis-MO -90.2 38.63|1800 Luisiana;1803 Alta Luisiana;1804 Estados Unidos
San_Antonio -98.49 29.42|1800 Vice-Reino da N;1812 Vice-Reino da N/Texas;1813 Vice-Reino da N
Nacogdoches -94.66 31.6|1811 Vice-Reino da N;1812 Texas;1813 Vice-Reino da N
Santa_Fe -105.94 35.69|1800 Vice-Reino da N
San_Francisco -122.42 37.77|1800 Vice-Reino da N
Astoria -123.83 46.19|1800 Povos/Chinook/Tenimo/Oregon/Klick;1811 Fort Astoria/Colúmbia/Estados Unidos/Povos/Astoria
Fort_Ross -123.24 38.51|1812 Fort Ross
Montreal -73.57 45.5|1800 Baixo Canadá
Toronto -79.38 43.65|1800 Alto Canadá;1814 Alto Canadá
Halifax -63.57 44.65|1800 Nova Esc
St_Johns -52.71 47.56|1800 Terra Nova
Cidade_do_México -99.13 19.43|1800 Vice-Reino da N;1814 Vice-Reino da N
Acapulco -99.89 16.85|1812 Vice-Reino da N;1813 México (ins
Oaxaca -96.72 17.07|1811 Vice-Reino da N;1812 México (ins;1813 México (ins;1814 Vice-Reino da N
Mérida -89.62 20.97|1800 Vice-Reino da N
Guatemala -90.51 14.63|1800 Capitania
Belize -88.2 17.5|1800 Assentamento
Havana -82.37 23.13|1800 Cuba
San_Juan -66.1 18.45|1800 Porto Rico
Santo_Domingo -69.9 18.48|1800 Santo Domingo (E;1801 Saint-Domingue;1802 Saint-Domingue/Santo Domingo;1806 Santo Domingo (F;1808 Santo Domingo (F;1809 Santo Domingo (E;1814 Santo Domingo (E
Porto_Príncipe -72.34 18.54|1800 Saint-Domingue;1804 Haiti/Império do Haiti;1807 República do Haiti;1814 República do Haiti
Cabo_Haitiano -72.2 19.76|1800 Saint-Domingue;1804 Haiti/Império do Haiti;1807 Estado do Haiti;1811 Reino do Haiti
Les_Cayes -73.75 18.2|1807 República do Haiti;1810 Estado do Sul;1811 Estado do Sul;1812 República do Haiti
Pointe-à-Pitre -61.53 16.24|1800 Guadalupe;1801 Guadalupe (gov;1810 Guadalupe (ocup;1814 Guadalupe
Castries -60.99 14.01|1800 Santa Lúcia (ocup;1802 Santa Lúcia;1803 Santa Lúcia/Índias Oc
Scarborough -60.74 11.18|1802 Tobago;1803 Índias Oc/Trin
Fort-de-France -61.07 14.6|1800 Martinica (ocup;1802 Martinica;1809 Martinica (ocup;1814 Martinica
Willemstad -68.93 12.11|1800 Curaçao;1803 Curaçao (Rep;1807 Curaçao (ocup
Bogotá -74.08 4.61|1800 Vice-Reino de Nova;1810 Nova Granada (jun;1811 Estado Livre;1813 Estado Livre;1814 Províncias Unidas de Nova
Tunja -73.36 5.54|1810 Nova Granada (jun;1812 Províncias Unidas de Nova
Cartagena -75.51 10.4|1800 Vice-Reino de Nova;1811 Províncias Unidas de Nova;1814 Províncias Unidas de Nova
Santa_Marta -74.2 11.24|1811 Vice-Reino de Nova;1812 Vice-Reino de Nova;1814 Vice-Reino de Nova
Pasto -77.28 1.21|1810 Vice-Reino de Nova;1812 Vice-Reino de Nova;1814 Vice-Reino de Nova
Panamá -79.52 8.98|1812 Vice-Reino de Nova
Caracas -66.9 10.49|1800 Capitania-Geral da Ven;1810 Junta;1811 Primeira Rep;1812 Capitania-Geral da Ven;1813 Segunda Rep;1814 Capitania-Geral da Ven
Quito -78.52 -0.23|1800 Vice-Reino de Nova;1809 Vice-Reino de Nova;1810 Estado de Quito;1811 Estado de Quito;1812 Vice-Reino
Guayaquil -79.9 -2.19|1800 Vice-Reino;1811 Vice-Reino de Nova
Lima -77.04 -12.05|1800 Vice-Reino do Peru;1814 Vice-Reino do Peru
Cusco -71.97 -13.53|1800 Vice-Reino do Peru;1814 Cusco
La_Paz -68.15 -16.5|1800 Vice-Reino do Rio;1810 Províncias Unidas do Rio;1811 Alto Peru;1812 Alto Peru;1814 Alto Peru
Potosí -65.75 -19.58|1809 Vice-Reino do Rio;1810 Províncias Unidas do Rio;1812 Alto Peru;1814 Alto Peru
Assunção -57.65 -25.29|1800 Vice-Reino do Rio;1810 Paraguai (E;1811 Paraguai;1814 Paraguai
Santiago -70.65 -33.46|1800 Capitania-Geral do Ch;1810 Chile (P;1813 Chile (P;1814 Capitania-Geral do Ch
Concepción -73.05 -36.83|1812 Chile (P;1813 Chile (P/Capitania;1814 Capitania-Geral do Ch
Valdivia -73.25 -39.81|1800 Capitania-Geral do Ch;1812 Capitania/Chile/Vice-Reino do Peru;1814 Capitania/Vice
Temuco -72.6 -38.74|1800 Wallmapu;1814 Wallmapu
Buenos_Aires -58.38 -34.6|1800 Vice-Reino do Rio;1806 Vice-Reino do Rio;1810 Províncias Unidas do Rio;1814 Províncias Unidas do Rio
Córdoba -64.18 -31.42|1810 Províncias Unidas do Rio;1814 Províncias Unidas do Rio
Tucumán -65.22 -26.82|1812 Províncias Unidas do Rio
Montevidéu -56.17 -34.9|1800 Vice-Reino do Rio;1810 Banda Oriental;1811 Banda Oriental;1812 Montevidéu;1813 Montevidéu;1814 Províncias Unidas do Rio
Maldonado -54.95 -34.9|1805 Vice-Reino do Rio;1806 Maldonado;1807 Vice-Reino do Rio
Durazno -56.52 -33.38|1814 Liga Federal
Corrientes -58.83 -27.47|1812 Províncias Unidas do Rio;1814 Liga Federal
São_Borja -56.0 -28.66|1800 Vice-Reino do Rio;1801 Estado do Brasil
Rio_de_Janeiro -43.2 -22.9|1800 Estado do Bra;1808 Estado do Brasil (Portugal; sede
Salvador -38.5 -12.97|1800 Estado do Bra
Belém -48.5 -1.45|1800 Estado do Bra/Estado do Gr;1814 Estado do Bra
Porto_Alegre -51.23 -30.03|1800 Estado do Bra
Caiena -52.33 4.92|1800 Guiana Fr;1808 Guiana Fr;1809 Guiana Fr;1814 Guiana Fr
Georgetown -58.16 6.8|1800 Demerara-Essequibo e Berbice (ocup;1802 Demerara-Essequibo e Berbice (Rep;1803 Demerara-Essequibo e Berbice (ocup;1814 Demer
Paramaribo -55.17 5.85|1800 Suriname (ocup;1802 Suriname (Rep;1803 Suriname (Rep;1804 Suriname (ocup;1814 Suriname (ocup
Sydney 151.21 -33.87|1800 Nova Gales
Hobart 147.33 -42.88|1800 Povos ab;1803 Povos ab/Terra de Van/Van/Nova Gales;1804 Terra de Van/Van/Nova Gales
Honolulu -157.86 21.31|1800 Reino do Hav
Lihue -159.37 21.98|1800 Reino de Kauai;1809 Reino de Kauai;1810 Reino do Hav
Papeete -149.57 -17.54|1800 Reino do Tai'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
