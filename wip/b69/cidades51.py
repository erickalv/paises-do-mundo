"""Prova do bloco 1525-1549: em cidades de resposta conhecida, que nome o app mostra em 31/dez (formas novas; onde não há, o mapa atual).
python3 cidades51.py [b51-formas.json]"""
import json,re,sys,comp
from shapely.geometry import shape,Point
from shapely.ops import unary_union
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else 'b51-formas.json')); S=[s for s in S if s['y0']<=1885]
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
T='''Moscou 37.62 55.75|1525 Grão-Principado;1546 Grão-Principado;1547 Czarado;1549 Czarado
Varsóvia 21.01 52.23|1525 Ducado da Mas;1526 Reino da Pol;1549 Reino da Pol
Praga 14.42 50.09|1525 Reino da Boê;1526 Monarquia de Hab;1549 Monarquia de Hab
Breslávia 17.03 51.11|1525 Reino da Boê;1526 Monarquia de Hab
Buda 19.04 47.5|1525 Reino da Hun;1526 Hungria (João;1527 Monarquia de Hab;1529 Hungria (João;1540 Hungria (João;1541 Império Otomano;1549 Império Otomano
Bratislava 17.11 48.15|1525 Reino da Hun;1527 Monarquia de Hab;1549 Monarquia de Hab
Cluj 23.6 46.77|1525 Reino da Hun;1530 Hungria (João;1540 Hungria (João;1541 Reino da Hungria O;1549 Reino da Hungria O
Zagreb 15.98 45.81|1525 Reino da Hun;1527 Monarquia de Hab;1549 Monarquia de Hab
Belgrado 20.46 44.82|1525 Império Otomano;1549 Império Otomano
Klis 16.52 43.56|1536 Monarquia de Hab/Reino da Hun;1537 Império Otomano
Esztergom 18.74 47.79|1542 Monarquia de Hab;1543 Império Otomano
Bender 29.48 46.83|1525 Principado da Mol;1537 Principado da Mol;1538 Império Otomano
Náuplia 22.8 37.57|1525 República de Ven;1539 República de Ven;1540 Império Otomano
Monemvasia 23.04 36.69|1539 República de Ven;1540 Império Otomano
Naxos 25.45 37.07|1525 Ducado de Naxos;1536 Ducado de Naxos;1537 Ducado de Naxos (trib;1549 Ducado de Naxos (trib
Herceg_Novi 18.54 42.46|1537 Império Otomano;1538 Castelnuovo;1539 Império Otomano
Florença 11.26 43.77|1525 República de Flo;1531 República de Flo;1532 Ducado de Flo;1549 Ducado de Flo
Milão 9.19 45.46|1525 Ducado de Milão;1534 Ducado de Milão;1535 Espanha;1549 Espanha
Parma 10.33 44.8|1525 Estados Papais;1544 Estados Papais;1545 Ducado de Parma;1546 Ducado de Parma;1547 Estados Papais;1549 Estados Papais
Piacenza 9.69 45.05|1544 Estados Papais;1545 Ducado de Parma;1547 Piacenza;1549 Piacenza
Módena 10.93 44.65|1525 Estados Papais;1526 Estados Papais;1527 Ducado de Ferrara, Módena e Reggio (Este;1549 Ducado de Ferrara, Módena e Reggio (Este
Camerino 13.07 43.14|1525 Ducado de Cam;1538 Ducado de Cam;1539 Estados Papais
Saluzzo 7.49 44.65|1525 Marquesado de Sal;1547 Marquesado de Sal;1548 Marquesado de Saluzzo (França)
Casale 8.45 45.13|1525 Marquesado de Mon;1535 Marquesado de Mon;1536 Ducado de Mân
Mântua 10.79 45.16|1525 Marquesado de Mân;1529 Marquesado de Mân;1530 Ducado de Mân
Gênova 8.93 44.42|1526 República de Gên;1527 Gênova (dom;1528 República de Gên
La_Valletta 14.43 35.89|1525 Espanha;1529 Espanha;1530 Malta;1549 Malta
Trípoli 13.18 32.86|1525 Trípoli (Esp;1529 Trípoli (Esp;1530 Trípoli (Cav;1549 Trípoli (Cav
Chambéry 5.92 45.57|1525 Ducado de Sab;1535 Ducado de Sab;1536 Saboia (ocup;1549 Saboia (ocup
Turim 7.69 45.07|1535 Ducado de Sab;1536 Piemonte (ocup;1549 Piemonte (ocup
Yverdon 6.64 46.78|1525 Ducado de Sab;1535 Ducado de Sab;1536 Antiga Conf
Lausanne 6.63 46.52|1525 Principado-Bispado de Lau;1535 Principado-Bispado de Lau;1536 Antiga Conf
Genebra 6.14 46.2|1525 Principado-Bispado de Gen;1533 Principado-Bispado de Gen;1534 República de Gen
Nantes -1.55 47.22|1525 Ducado da Bre;1531 Ducado da Bre;1532 Reino da Fra
Boulogne 1.61 50.72|1543 Reino da Fra;1544 Boulogne;1549 Boulogne
Haddington -2.78 55.96|1547 Reino da Esc;1548 Haddington;1549 Reino da Esc
Utrecht 5.12 52.09|1525 Principado-Bispado de Utr;1527 Principado-Bispado de Utr;1528 Países Baixos dos Hab
Groninga 6.57 53.22|1525 Ducado de Gue;1535 Ducado de Gue;1536 Países Baixos dos Hab
Arnhem 5.91 51.98|1525 Ducado de Gue;1542 Ducado de Gue;1543 Países Baixos dos Hab
Roermond 5.99 51.19|1542 Ducado de Gue;1543 Países Baixos dos Hab
Stuttgart 9.18 48.78|1525 Ducado de Württemberg (gov;1533 Ducado de Württemberg (gov;1534 Ducado de Württemberg
Wittenberg 12.65 51.87|1525 Eleitorado da Saxônia (ramo;1546 Eleitorado da Saxônia (ramo;1547 Eleitorado da Saxônia
Dresden 13.74 51.05|1525 Ducado da Saxônia (ramo alb;1546 Ducado da Saxônia (ramo alb;1547 Eleitorado da Saxônia
Leipzig 12.37 51.34|1546 Ducado da Saxônia (ramo alb;1547 Eleitorado da Saxônia
Weimar 11.33 50.98|1525 Eleitorado da Saxônia (ramo;1546 Eleitorado da Saxônia (ramo;1547 Ducado da Saxônia (ramo ern
Küstrin 14.65 52.58|1534 Eleitorado de Brand;1535 Margraviato de Brandemburgo-K
Wolfenbüttel 10.53 52.16|1541 Principado de Brun;1542 Brunsvique-Wol;1546 Brunsvique-Wol;1547 Principado de Brun
Münster 7.63 51.96|1533 Principado-Bispado de Mün;1534 Münster (ana;1535 Principado-Bispado de Mün
Constança 9.18 47.685|1525 Cidade Livre Imperial de Con;1547 Cidade Livre Imperial de Con;1548 Monarquia de Hab
Copenhague 12.57 55.68|1533 Dinamarca-Nor;1534 Dinamarca (par;1535 Dinamarca (par;1536 Dinamarca-Nor
Odense 10.39 55.4|1533 Dinamarca-Nor;1534 Dinamarca (par;1535 Dinamarca-Nor
Dublin -6.26 53.35|1525 Senhorio da Irl;1541 Senhorio da Irl;1542 Reino da Irl
Van 43.38 38.5|1533 Pérsia;1534 Império Otomano;1535 Pérsia;1547 Pérsia;1548 Império Otomano
Bagdá 44.37 33.32|1525 Pérsia;1533 Pérsia;1534 Império Otomano;1549 Império Otomano
Baçorá 47.78 30.51|1525 Emirado de Baç;1545 Emirado de Baç;1546 Império Otomano
Shamakhi 48.64 40.63|1525 Xirvan;1537 Xirvan;1538 Pérsia
Shaki 47.17 41.2|1525 Canato de Sha;1549 Canato de Sha
Cabul 69.17 34.53|1525 Cabul (Bab;1526 Império Mogol;1539 Império Mogol;1540 Cabul e Kan;1549 Cabul e Kan
Délhi 77.21 28.65|1525 Sultanato de Dél;1526 Império Mogol;1539 Império Mogol;1540 Império Suri;1549 Império Suri
Multan 71.47 30.2|1525 Sultanato de Mul;1526 Sultanato de Mul
Gaur 88.13 24.87|1525 Sultanato de Bengala;1537 Sultanato de Bengala;1538 Império Mogol;1540 Império Suri
Mandu 75.4 22.34|1525 Sultanato de Mal;1530 Sultanato de Mal;1531 Sultanato de Guz
Diu 70.98 20.72|1534 Sultanato de Guz;1535 Diu/Goa;1549 Diu/Goa
Hampi 76.46 15.34|1525 Império de Vij;1549 Império de Vij
Raigama 80.1 6.7|1525 Reino de Rai;1537 Reino de Rai
Ava 95.98 21.86|1525 Reino de Ava;1526 Reino de Ava;1527 Ava (Conf;1549 Ava (Conf
Pegu 96.48 17.34|1525 Reino de Han;1537 Reino de Han;1539 Reino de Tou;1549 Reino de Tou
Hanói 105.84 21.03|1525 Đại Việt (dinastia Lê);1527 Đại Việt (dinastia Mạc);1542 Đại Việt (dinastia Mạc);1549 Đại Việt do Nor
Kediri 112.01 -7.82|1525 Majapahit;1526 Majapahit;1527 Ducado de Sur/Sultanato de Dem
Túnis 10.18 36.8|1525 Reino Haf;1533 Reino Haf;1534 Tunísia (ocup;1535 Reino Haf;1549 Reino Haf
Annaba 7.76 36.9|1534 Regência;1535 Bona;1540 Bona;1541 Regência
Bugia 5.07 36.75|1525 Bugia;1549 Bugia
Fez -5.0 34.03|1525 Reino Oat;1548 Reino Oat;1549 Sultanato Saad
Marraquexe -7.99 31.63|1525 Sultanato Saad;1549 Sultanato Saad
Safim -9.23 32.3|1525 Safim;1540 Safim;1541 Sultanato Saad
Arzila -6.03 35.46|1525 Arzila;1549 Arzila
Axum 38.72 14.13|1530 Abissínia/Império Eti;1535 Etiópia (ocup;1542 Etiópia (ocup;1543 Abissínia/Império Eti
Saná 44.2 15.35|1525 Mamelucos/Taíridas/Imamato;1547 Império Otomano
Zabid 43.32 14.2|1525 Mamelucos;1537 Mamelucos;1538 Império Otomano
Tzintzuntzan -101.58 19.63|1525 Reino Pur;1529 Reino Pur;1530 Nova Espanha;1549 Vice-Reino da Nova
Cidade_do_México -99.13 19.43|1525 Nova Espanha;1534 Nova Espanha;1535 Vice-Reino da Nova
Guatemala -90.73 14.56|1525 Governações;1542 Governações;1543 Capitania
Cusco -71.97 -13.53|1533 Governação da Nova C;1541 Governação da Nova C;1542 Vice-Reino do Peru;1544 Peru (reb;1547 Peru (reb;1548 Vice-Reino do Peru
Quito -78.51 -0.22|1534 Governação da Nova C;1542 Vice-Reino do Peru;1546 Peru (reb
Potosí -65.75 -19.58|1533 Collas;1537 Collas;1538 Governação da Nova C;1549 Vice-Reino do Peru
Santiago -70.65 -33.45|1533 Diaguitas;1540 Diaguitas;1541 Capitania-Geral do Chi;1549 Capitania-Geral do Chi
Salta -65.41 -24.79|1533 Diaguitas;1549 Diaguitas
Assunção -57.63 -25.28|1536 Tekohá;1537 Vice-Reino do Peru;1549 Vice-Reino do Peru
Bogotá -74.08 4.61|1538 Novo Reino de Gra;1541 Novo Reino de Gra;1542 Vice-Reino do Peru
Santa_Marta -74.2 11.23|1525 Santa Marta;1541 Santa Marta;1542 Vice-Reino do Peru
Cartagena -75.51 10.4|1533 Cartagena;1541 Cartagena;1542 Vice-Reino do Peru
Coro -69.67 11.4|1527 Província da Ven;1528 Província da Venezuela (con;1545 Província da Venezuela (con;1546 Províncias da Ven
Panamá -79.52 8.98|1525 Castela do Ouro;1541 Castela do Ouro;1542 Vice-Reino do Peru
Olinda -34.86 -8.01|1534 Capitanias;1548 Capitanias;1549 Estado do Brasil
São_Vicente -46.39 -23.97|1532 São Vicente;1533 São Vicente;1534 Capitanias;1549 Estado do Brasil
Montevidéu -56.1 -34.7|1525 Charruas;1537 Charruas;1549 Charruas;1550 Charruas;1623 Charruas;1624 Vice-Reino do Peru
Corrientes -58.7 -27.6|1525 Charruas;1533 Charruas;1549 Charruas;1587 Charruas;1588 Vice-Reino do Peru
Salto -57.5 -31.4|1525 Charruas;1549 Charruas
Asunção -57.5 -25.35|1536 Tekohá;1537 Vice-Reino do Peru;1549 Vice-Reino do Peru
Jodhpur 73.02 26.24|1543 Reinos rajputes (Mewar, Marwar, Amber e ;1544 Império Suri;1545 Reinos rajputes (Mewar, Marwar, Amber e 
Smolensk 32.05 54.78|1525 Grão-Principado de Moscou;1537 Grão-Principado de Moscou;1549 Czarado
Pinerolo 7.33 44.88|1525 Ducado de Saboia;1537 Piemonte (ocup;1549 Piemonte (ocup
Gex 6.06 46.33|1525 Ducado de Saboia;1537 Antiga Conf;1549 Antiga Conf
Thonon 6.48 46.37|1525 Ducado de Saboia;1537 Antiga Conf;1549 Antiga Conf
Szigetvár 17.8 46.05|1525 Reino da Hungria;1537 Monarquia de Hab;1549 Monarquia de Hab
Kandahar 65.7 31.62|1525 Cabul (Babur);1537 Império Mogol;1549 Cabul e Kan
Lahore 74.34 31.55|1525 Sultanato de Délhi (dinastia Lodi);1537 Império Mogol;1549 Império Suri
Patna 85.14 25.6|1525 Bihar (chefes afegãos);1537 Bihar (Sher Khan);1549 Império Suri
Dhaka 90.41 23.81|1525 Sultanato de Bengala (dinastia Hussain S;1537 Sultanato de Bengala (dinastia Hussain S;1549 Império Suri
Bago 96.48 17.34|1525 Reino de Hanthawaddy (Pegu);1537 Reino de Hanthawaddy (Pegu);1549 Reino de Toungoo (Birmânia)
Gifu 136.76 35.42|1525 Outros domínios do Japão (período Sengok;1537 Outros domínios do Japão (período Sengok;1549 Clã Saitō
Tlemcen -1.32 34.88|1525 Reino Zianida de Tlemcen;1537 Reino Zianida de Tlemcen;1549 Reino Zianida de Tlemcen
La_Goleta 10.305 36.818|1525 Reino Haféssida de Túnis;1537 La Goleta;1549 La Goleta
Vilcabamba -73.2 -12.9|1525 Império Inca;1537 Reino Inca;1549 Reino Inca
Salvador -38.5 -12.97|1525 Povos indígenas;1537 Capitanias do Brasil (Portugal);1549 Estado do Bra
Bourg 5.23 46.2|1525 Ducado de Saboia;1537 Saboia (ocupação francesa);1549 Saboia (ocupação francesa)
Fiľakovo 19.82 48.27|1525 Reino da Hungria;1537 Monarquia de Habsburgo;1549 Monarquia de Habsburgo
Dhaka_Gaur 88.14 25.0|1525 Sultanato de Bengala (dinastia Hussain S;1537 Sultanato de Bengala (dinastia Hussain S;1549 Império Suri
Bourg-en-Bresse 5.23 46.2|1525 Ducado de Saboia;1537 Saboia (ocupação francesa);1549 Saboia (ocupação francesa)
Daca 90.41 23.81|1525 Sultanato de Bengala (dinastia Hussain S;1537 Sultanato de Bengala (dinastia Hussain S;1549 Império Suri
Hooghly 88.39 22.9|1525 Sultanato de Bengala (dinastia Hussain S;1537 Sultanato de Bengala (dinastia Hussain S;1549 Império Suri
Prome 95.22 18.82|1525 Reino de Prome;1537 Reino de Prome;1549 Reino de Toungoo (Birmânia)
Brașov 25.6 45.65|1525 Reino da Hungria;1537 Hungria (João Zápolya);1549 Reino da Hungria Oriental (vassalo otoma
Yangon 96.15 16.8|1525 Reino de Hanthawaddy (Pegu);1537 Reino de Hanthawaddy (Pegu);1549 Reino de Toungoo (Birmânia)
Lučenec_Sul 19.66 48.2|1525 Reino da Hungria;1537 Monarquia de Habsburgo;1549 Monarquia de Habsburgo
Murshidabad 88.27 24.18|1525 Sultanato de Bengala (dinastia Hussain S;1537 Sultanato de Bengala (dinastia Hussain S;1549 Império Suri
Midnapore 87.32 22.42|1525 Sultanato de Bengala (dinastia Hussain S;1537 Sultanato de Bengala (dinastia Hussain S;1549 Império Suri
Košice 21.26 48.72|1525 Reino da Hungria;1537 Hungria (João Zápolya);1549 Reino da Hungria Oriental (vassalo otoma
Altenburg 12.43 50.99|1525 Eleitorado da Saxônia (ramo ernestino);1537 Eleitorado da Saxônia (ramo ernestino);1549 Ducado da Saxônia (ramo ernestino)
Palmares -36.05 -9.17|1525 Povos indígenas;1537 Capitanias do Brasil (Portugal);1549 Povos indígenas
Venlo 6.17 51.37|1525 Ducado de Gueldres;1537 Ducado de Gueldres;1549 Países Baixos dos Habsburgo
Jacarta 106.83 -6.18|1525 Reino da Sunda (Pajajaran);1537 Sultanato de Cirebon;1549 Sultanato de Cirebon
Karlsruhe 8.4 49.01|1525 Margraviato de Baden;1537 Margraviato de Baden-Pforzheim;1549 Margraviato de Baden-Pforzheim
Kassa_Košice 21.26 48.72|1525 Reino da Hungria;1537 Hungria (João Zápolya);1549 Reino da Hungria Oriental (vassalo otoma
Satu_Mare 22.88 47.79|1525 Reino da Hungria;1537 Hungria (João Zápolya);1549 Reino da Hungria Oriental (vassalo otoma
Fenestrelle 7.05 45.04|1525 Ducado de Saboia;1537 Piemonte (ocupação francesa);1549 Piemonte (ocupação francesa)
Gota 10.7 50.95|1525 Eleitorado da Saxônia (ramo ernestino);1537 Eleitorado da Saxônia (ramo ernestino);1549 Ducado da Saxônia (ramo ernestino)
Lugoj 21.9 45.69|1525 Reino da Hungria;1537 Hungria (João Zápolya);1549 Reino da Hungria Oriental (vassalo otoma
Debrecen 21.63 47.53|1525 Reino da Hungria;1537 Hungria (João Zápolya);1549 Reino da Hungria Oriental (vassalo otoma
Farrukhabad 79.58 27.40|1525 Sultanato de Délhi (dinastia Lodi);1537 Império Mogol;1549 Império Suri
Lucknow 80.95 26.85|1525 Sultanato de Délhi (dinastia Lodi);1537 Império Mogol;1549 Império Suri
Benares 82.97 25.32|1525 Sultanato de Délhi (dinastia Lodi);1537 Império Mogol;1549 Império Suri
Bharatpur 77.49 27.22|1525 Sultanato de Délhi (dinastia Lodi);1537 Império Mogol;1549 Império Suri
Varanasi 83.0 25.32|1525 Sultanato de Délhi (dinastia Lodi);1537 Império Mogol;1549 Império Suri
Bahawalpur 71.68 29.4|1525 Sultanato de Multan (Langah);1537 Império Mogol;1549 Império Suri
Delhi 77.21 28.65|1525 Sultanato de Délhi (dinastia Lodi);1537 Império Mogol;1549 Império Suri
Agra 78.02 27.18|1525 Sultanato de Délhi (dinastia Lodi);1537 Império Mogol;1549 Império Suri
Ujjain 75.77 23.18|1525 Sultanato de Malwa;1537 Sultanato de Malwa;1549 Império Suri
Bareilly 79.42 28.36|1525 Sultanato de Délhi (dinastia Lodi);1537 Império Mogol;1549 Império Suri
Serang 106.15 -6.15|1525 Reino da Sunda (Pajajaran);1537 Sultanato de Cirebon;1549 Sultanato de Cirebon
Rampur 79.03 28.81|1525 Sultanato de Délhi (dinastia Lodi);1537 Império Mogol;1549 Império Suri
Patiala 76.39 30.34|1525 Sultanato de Délhi (dinastia Lodi);1537 Império Mogol;1549 Império Suri
Nagykanizsa 16.99 46.45|1525 Reino da Hungria;1537 Monarquia;1549 Monarquia
Taungu 96.43 18.94|1525 Reino de Toungoo;1537 Reino de Toungoo;1549 Reino de Toungoo (Birmânia)
Vác 19.13 47.78|1525 Reino da Hungria;1537 Hungria (João Zápolya);1549 Império Otomano
Şamaxı 48.64 40.63|1525 Xirvan (xirvanxás);1537 Xirvan (xirvanxás);1549 Pérsia
Rastatt 8.2 48.86|1525 Margraviato de Baden;1537 Margraviato de Baden-Baden;1549 Margraviato de Baden-Baden
Cao_Bằng 106.26 22.67|1525 Đại Việt (dinastia Lê);1537 Đại Việt (dinastia Mạc);1549 Đại Việt do Norte (dinastia Mạc)
Hue 107.59 16.46|1525 Đại Việt (dinastia Lê);1537 Đại Việt (dinastia Mạc);1549 Đại Việt (dinastia Lê, senhores Trịnh)
Kinsale -8.52 51.71|1525 Senhorio da Irlanda (Inglaterra);1537 Senhorio da Irlanda (Inglaterra);1549 Reino da Irl
Brno 16.61 49.2|1525 Reino da Boêmia (Jagelões);1537 Monarquia;1549 Monarquia
Viena 16.37 48.21|1525 Terras dos Habsburgo (Áustria);1537 Monarquia;1549 Monarquia
Nijni_Novgorod 44.0 56.33|1525 Grão-Principado de Moscou;1537 Grão-Principado de Moscou;1549 Czarado
Budapeste_46 19.04 47.5|1525 Reino da Hungria;1537 Hungria (João Zápolya);1549 Império Oto
Székesfehérvár 18.41 47.19|1525 Reino da Hungria;1537 Hungria (João Zápolya);1549 Império Oto
Surabaya 112.74 -7.26|1525 Majapahit (Daha);1537 Sultanato de Demak;1549 Ducado de Sur
Recife -34.93 -8.06|1525 Povos indígenas;1537 Capitanias do Brasil (Portugal);1549 Estado do Bra
Pilsen 13.38 49.75|1525 Reino da Boêmia (Jagelões);1537 Monarquia de Habsburgo;1549 Monarquia de Habsburgo
Dorogobuzh 33.3 54.91|1525 Grão-Principado de Moscou;1537 Grão-Principado de Moscou;1549 Czarado da Rússia
Starodub 32.77 52.59|1525 Grão-Principado de Moscou;1537 Grão-Principado de Moscou;1549 Czarado da Rússia
Salé -6.8 34.04|1525 Reino Oatácida de Fez;1537 Reino Oatácida de Fez;1549 Sultanato Saadiano (Marrocos)
Tétouan -5.4 35.55|1525 Reino Oatácida de Fez;1537 Reino Oatácida de Fez;1549 Sultanato Saadiano (Marrocos)
Rabat -6.83 34.0|1525 Reino Oatácida de Fez;1537 Reino Oatácida de Fez;1549 Sultanato Saadiano (Marrocos)
Baturyn 32.88 51.34|1525 Grão-Principado de Moscou;1537 Grão-Principado de Moscou;1549 Czarado da Rússia
Hlukhiv 33.91 51.68|1525 Grão-Principado de Moscou;1537 Grão-Principado de Moscou;1549 Czarado da Rússia
Agadir -9.55 30.42|1525 Safim, Azamor e Santa Cruz do Cabo de Gu;1537 Safim, Azamor e Santa Cruz do Cabo de Gu;1549 Sultanato Saadiano (Marrocos)
Mehdia -6.65 34.26|1525 Reino Oatácida de Fez;1537 Reino Oatácida de Fez;1549 Sultanato Saadiano (Marrocos)
Malang 112.63 -7.98|1525 Majapahit (Daha);1537 Ducado de Surabaya e aliados (Madura, Tu;1549 Ducado de Surabaya e aliados (Madura, Tu
São_Petersburgo 30.35 59.93|1525 Grão-Principado de Moscou;1537 Grão-Principado de Moscou;1549 Czarado da Rússia
Bautzen 14.42 51.18|1525 Reino da Boêmia (Jagelões);1537 Monarquia de Habsburgo;1549 Monarquia de Habsburgo
Linz 14.29 48.31|1525 Terras dos Habsburgo (Áustria);1537 Monarquia;1549 Monarquia
Stralsund 13.08 54.31|1525 Ducado da Pomerânia;1537 Ducado da Pomerânia-Wolgast;1549 Ducado da Pomerânia-Wolgast
Szczecin 14.55 53.43|1525 Ducado da Pomerânia;1537 Ducado da Pomerânia-Stettin;1549 Ducado da Pomerânia-Stettin
Sana 44.21 15.35|1525 Imamato zaidita do Iêmen;1537 Imamato zaidita do Iêmen;1549 Império Otomano
Kołobrzeg 15.6 54.15|1525 Ducado da Pomerânia;1537 Ducado da Pomerânia-Stettin;1549 Ducado da Pomerânia-Stettin
Providência -81.37 13.35|1525 Povos indígenas (Santa Marta espanhola d;1537 Povos indígenas (Santa Marta espanhola d;1549 Vice-Reino do Peru (Espanha)
Lębork 17.75 54.54|1525 Ducado da Pomerânia;1537 Ducado da Pomerânia-Stettin;1549 Ducado da Pomerânia-Stettin
Gryfino_leste 14.6 53.25|1525 Ducado da Pomerânia;1537 Ducado da Pomerânia-Stettin;1549 Ducado da Pomerânia-Stettin
Surabaia 112.7 -7.3|1525 Majapahit (Daha);1537 Sultanato de Demak;1549 Ducado de Surabaya e aliados (Madura, Tu
Aden 45.03 12.79|1525 Taíridas de Áden;1537 Taíridas de Áden;1549 Império Otomano
Áden 45.0 12.79|1525 Taíridas de Áden;1537 Taíridas de Áden;1549 Império Otomano
Moca 43.25 13.32|1525 Mamelucos de Zabid;1537 Mamelucos de Zabid;1549 Império Oto
Sedan 4.94 49.7|1525 Senhorio de Sedan;1537 Senhorio de Sedan;1549 Senhorio de Sedan
Limerick -8.6 52.65|1525 Senhorio da Irlanda (Inglaterra);1537 Senhorio da Irlanda (Inglaterra);1549 Reino da Irlanda
Galway -8.95 53.3|1525 Senhorio da Irlanda (Inglaterra);1537 Senhorio da Irlanda (Inglaterra);1549 Reino da Irlanda
Freiburg 7.85 48.0|1525 Terras dos Habsburgo (Áustria);1537 Monarquia;1549 Monarquia
Belize -88.2 17.5|1525 Dzuluinicob (província maia);1537 Dzuluinicob (província maia);1549 Vice-Reino da Nova Esp
Kharkiv 36.23 49.99|1525 Grão-Principado de Moscou;1537 Grão-Principado de Moscou;1549 Czarado
Budapeste_45 19.04 47.5|1525 Reino da Hungria;1537 Hungria (João Zápolya);1549 Império Oto
Bratislava_45 17.11 48.17|1525 Reino da Hungria;1537 Monarquia;1549 Monarquia
Nagapattinam 79.83 10.77|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Philippeville 4.54 50.2|1525 Principado-Bispado de Liège;1537 Principado-Bispado de Liège;1549 Principado-Bispado de Liège
Mariembourg 4.52 50.1|1525 Principado-Bispado de Liège;1537 Principado-Bispado de Liège;1549 Principado-Bispado de Liège
Mortara 8.74 45.25|1525 Ducado de Milão (Sforza);1537 Espanha;1549 Espanha
Budapeste 19.04 47.5|1525 Reino da Hungria;1537 Hungria (João Zápolya);1549 Império Oto
Komárno 18.13 47.76|1525 Reino da Hungria;1537 Monarquia;1549 Monarquia
Mumbai 72.88 19.07|1525 Sultanato de Guzerate;1537 Província do Norte;1549 Província do Norte
Padang 100.4 -0.93|1525 Reino de Pagaruyung (Minangkabau);1537 Reino de Pagaruyung (Minangkabau);1549 Sultanato de Ac
Colônia_do_Sacramento -57.75 -34.42|1525 Charruas, chanás e guaranis;1537 Charruas, chanás e guaranis;1549 Charruas, chanás e guaranis
Bratislava_44 17.11 48.15|1525 Reino da Hungria;1537 Monarquia;1549 Monarquia
Lima -77.03 -12.05|1525 Império Inca;1537 Governação da Nova Castela (Espanha);1549 Vice-Reino do Pe
Alessandria 8.61 44.91|1525 Ducado de Milão (Sforza);1537 Espanha;1549 Espanha
Merano 11.16 46.67|1525 Terras dos Habsburgo (Áustria);1537 Monarquia;1549 Monarquia
Neuchâtel 6.93 47.0|1525 Condado de Neuchâtel;1537 Condado de Neuchâtel;1549 Condado de Neuchâtel
Novara 8.62 45.45|1525 Ducado de Milão (Sforza);1537 Espanha;1549 Espanha
Vigevano 8.86 45.32|1525 Ducado de Milão (Sforza);1537 Espanha;1549 Espanha
Siak 102.05 0.8|1525 Sultanato de Malaca (corte exilada em Bi;1537 Sultanato de Joh;1549 Sultanato de Joh
Caracas -66.9 10.48|1525 Povos indígenas;1537 Província da Venezuela (concessão aos We;1549 Caracas, cumanagotos e outros povos
Rosário -60.65 -32.95|1525 Puelmapu (mapuches, ranqueles e tehuelch;1537 Puelmapu (mapuches, ranqueles e tehuelch;1549 Puelmapu (mapuches, ranqueles e tehuelch
Brod 18.0 45.1|1525 Reino da Hungria;1537 Império Oto/Monarquia;1549 Império Oto/Monarquia
Orenburg 55.1 51.77|1525 Grão-Principado de Moscou;1537 Grão-Principado de Moscou;1549 Czarado
Thane 72.97 19.2|1525 Sultanato de Guzerate;1537 Província do N;1549 Província do N
Bassein 72.83 19.37|1525 Sultanato de Guzerate;1537 Província do N;1549 Província do N
Kirkuk 44.39 35.47|1525 Pérsia;1537 Império Oto;1549 Império Oto
Kuala_Selangor 101.28 3.33|1525 Sultanato de Malaca (corte exilada em Bi;1537 Sultanato de Joh;1549 Sultanato de Joh
Santo_Ângelo -54.26 -28.3|1525 Charruas, chanás e guaranis;1537 Charruas, chanás e guaranis;1549 Charruas, chanás e guaranis
Roatán -86.53 16.33|1525 Governações da Guatemala, Honduras e Nic;1537 Governações da Guatemala, Honduras e Nic;1549 Capitania-Geral da Gua
Rivera -55.55 -30.9|1525 Charruas, chanás e guaranis;1537 Charruas, chanás e guaranis;1549 Charruas, chanás e guaranis
Masoller -55.19 -31.16|1525 Charruas, chanás e guaranis;1537 Charruas, chanás e guaranis;1549 Charruas, chanás e guaranis
Encarnação -55.87 -27.3|1525 Mbya;1537 Vice-Reino do Peru;1549 Vice-Reino do Peru
Gondar 37.46 12.6|1525 Abissínia;1537 Etiópia (ocupação do Sultanato de Adal);1549 Abissínia
Quelimane 36.89 -17.88|1525 Povos bantos;1537 Povos bantos;1549 Moçambique/África Oriental Port
Antananarivo 47.52 -18.91|1525 Chefias merinas;1537 Chefias merinas;1549 Reino/Reinos de Ime
La_Paz -68.15 -16.5|1525 Império Inca;1537 Collas, charcas e outros povos do Collao;1549 Vice-Reino do Peru
Tartu 26.72 58.38|1525 Bispado de Dor;1537 Bispado de Dor;1549 Bispado de Dor
Cēsis 25.27 57.31|1525 Livônia (Ordem;1537 Livônia (Ordem;1549 Livônia (Ordem
Riga 24.11 56.95|1525 Livônia (Ordem/Arcebispado de Riga;1537 Livônia (Ordem/Arcebispado de Riga;1549 Livônia (Ordem/Arcebispado de Riga
Tallinn 24.75 59.44|1525 Livônia (Ordem;1537 Livônia (Ordem;1549 Livônia (Ordem
Kuressaare 22.49 58.25|1525 Bispado de Ösel;1537 Bispado de Ösel;1549 Bispado de Ösel
Jelgava 23.72 56.65|1525 Livônia (Ordem;1537 Livônia (Ordem;1549 Livônia (Ordem
Vilnius 25.28 54.69|1525 Grão-Ducado da Lit;1537 Grão-Ducado da Lit;1549 Grão-Ducado da Lit
Kiev 30.52 50.45|1525 Grão-Ducado da Lit;1537 Grão-Ducado da Lit;1549 Grão-Ducado da Lit
Cracóvia 19.94 50.06|1525 Reino da Pol;1537 Reino da Pol;1549 Reino da Pol
Lviv 24.03 49.84|1525 Reino da Pol;1537 Reino da Pol;1549 Reino da Pol
Polotsk 28.79 55.49|1525 Grão-Ducado da Lit;1537 Grão-Ducado da Lit;1549 Grão-Ducado da Lit
Kazan 49.12 55.79|1525 Canato de Caz;1537 Canato de Caz;1549 Canato de Caz
Astracã 48.04 46.35|1525 Canato de Astrac;1537 Canato de Astrac;1549 Canato de Astrac
Ufa 55.97 54.74|1525 Bashk;1537 Bashk;1549 Bashk
Dithmarschen_Heide 9.1 54.2|1525 República de Dith;1537 República de Dith;1549 República de Dith
Kassel 9.48 51.31|1525 Landgraviato de Hesse;1537 Landgraviato de Hesse;1549 Landgraviato de Hesse
Kulmbach 11.45 50.11|1525 Margraviato de Brandemburgo-Kulm;1537 Margraviato de Brandemburgo-Kulm;1549 Margraviato de Brandemburgo-Kulm
Jever 7.9 53.57|1525 Senhorio de Jever;1537 Senhorio de Jever;1549 Senhorio de Jever
Schwerin 11.41 53.63|1525 Ducado de Mecklemburgo;1537 Ducado de Mecklemburgo;1549 Ducado de Mecklemburgo
Metz 6.18 49.12|1525 Bispados de Metz;1537 Bispados de Metz;1549 Bispados de Metz
Calais 1.86 50.95|1525 Pale de Cal;1537 Pale de Cal;1549 Pale de Cal
Bruxelas 4.35 50.85|1525 Países Baixos dos Hab;1537 Países Baixos dos Hab;1549 Países Baixos dos Hab
Siena 11.33 43.32|1525 República de Siena;1537 República de Siena;1549 República de Siena
Montalcino 11.49 43.06|1525 República de Siena;1537 República de Siena;1549 República de Siena
Nicósia 33.36 35.17|1525 Reino de Chipre;1537 Reino de Chipre;1549 Reino de Chipre
Quios 26.1 38.37|1525 Quios;1537 Quios;1549 Quios
Ulcinj 19.21 41.93|1525 República de Ven;1537 República de Ven;1549 República de Ven
Lisboa -9.14 38.71|1525 Reino de Portugal;1537 Reino de Portugal;1549 Reino de Portugal
Tabriz 46.29 38.08|1525 Pérsia;1537 Pérsia;1549 Pérsia
Tbilisi 44.8 41.72|1525 Reinos de Kartli e Kakheti;1537 Reinos de Kartli e Kakheti;1549 Reinos de Kartli e Kakheti
Ahmedabad 72.58 23.02|1525 Sultanato de Guz;1537 Sultanato de Guz;1549 Sultanato de Guz
Cuttack 85.88 20.46|1525 Reino de Orissa;1537 Reino de Orissa;1549 Reino de Orissa
Madurai 78.12 9.93|1525 Império de Vij;1537 Império de Vij;1549 Império de Vij
Goa 73.83 15.5|1525 Goa (Índia;1537 Goa (Índia;1549 Goa (Índia
Colombo 79.86 6.93|1525 Reino de Kotte/Ceilão;1537 Reino de Kotte/Ceilão;1549 Reino de Kotte/Ceilão
Kotte 79.9 6.89|1525 Reino de Kotte;1537 Reino de Kotte;1549 Reino de Kotte
Jaffna 80.02 9.67|1525 Reino de Jaffna;1537 Reino de Jaffna;1549 Reino de Jaffna
Mrauk-U 93.19 20.59|1525 Reino de Mrauk;1537 Reino de Mrauk;1549 Reino de Mrauk
Chiang_Mai 98.98 18.79|1525 Reino de Lan Na;1537 Reino de Lan Na;1549 Reino de Lan Na
Ayutthaya 100.57 14.35|1525 Reino de Ayutthaya (Sião);1537 Reino de Ayutthaya (Sião);1549 Reino de Ayutthaya (Sião)
Vientiane 102.6 17.97|1525 Reino de Lan Xang;1537 Reino de Lan Xang;1549 Reino de Lan Xang
Malaca 102.25 2.19|1525 Malaca;1537 Malaca;1549 Malaca
Demak 110.64 -6.89|1525 Sultanato de Dem;1537 Sultanato de Dem;1549 Sultanato de Dem
Pequim 116.4 39.9|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Kyoto 135.77 35.01|1525 Clã Miy/Outros;1537 Clã Miy/Outros;1549 Clã Miy/Outros
Yamaguchi 131.47 34.18|1525 Clã Ōuchi;1537 Clã Ōuchi;1549 Clã Ōuchi
Nagoya 136.9 35.18|1525 Clã Oda;1537 Clã Oda;1549 Clã Oda
Fukui 136.22 36.06|1525 Clã Asa;1537 Clã Asa;1549 Clã Asa
Shizuoka 138.38 34.98|1525 Clã Ima;1537 Clã Ima;1549 Clã Ima
Matsue 133.05 35.47|1525 Clã Ama;1537 Clã Ama;1549 Clã Ama
Argel 3.06 36.77|1525 Regência de Arg;1537 Regência de Arg;1549 Regência de Arg
Bejaia 5.07 36.75|1525 Bugia;1537 Bugia;1549 Bugia
Orã -0.64 35.7|1525 Orã;1537 Orã;1549 Orã
Mombaça 39.60 -3.95|1525 Sultanato de Mom;1537 Sultanato de Mom;1549 Sultanato de Mom
Harar 42.12 9.31|1525 Sultanato de Adal;1537 Sultanato de Adal;1549 Sultanato de Adal
Gao -0.04 16.27|1525 Império Songai;1537 Império Songai;1549 Império Songai
Temuco -72.6 -38.74|1525 Wallmapu;1537 Wallmapu;1549 Wallmapu
Moers 6.63 51.45|1525 Condado de Moers (N;1537 Condado de Moers (N;1549 Condado de Moers (N
Ehrenbreitstein 7.615 50.365|1525 Eleitorado de Tré;1537 Eleitorado de Tré;1549 Eleitorado de Tré
Antuérpia 4.4 51.22|1525 Países Baixos dos Habsburgo;1537 Países Baixos dos Habsburgo;1549 Países Baixos dos Habsburgo
Cambrai 3.24 50.18|1525 Países Baixos dos Habsburgo;1537 Países Baixos dos Habsburgo;1549 Países Baixos dos Habsburgo
Lille 3.06 50.63|1525 Países Baixos dos Habsburgo;1537 Países Baixos dos Habsburgo;1549 Países Baixos dos Habsburgo
Reval 24.75 59.44|1525 Livônia (Ordem Teutônica);1537 Livônia (Ordem Teutônica);1549 Livônia (Ordem Teutônica)
Põltsamaa 25.97 58.65|1525 Livônia (Ordem Teutônica);1537 Livônia (Ordem Teutônica);1549 Livônia (Ordem Teutônica)
Junagadh 70.46 21.52|1525 Sultanato de Guzerate;1537 Sultanato de Guzerate;1549 Sultanato de Guzerate
Udaipur 73.71 24.58|1525 Reinos rajputes (Mewar, Marwar, Amber e ;1537 Reinos rajputes (Mewar, Marwar, Amber e ;1549 Reinos rajputes (Mewar, Marwar, Amber e 
Quioto 135.77 35.01|1525 Outros domínios do Japão (período Sengok;1537 Outros domínios do Japão (período Sengok;1549 Outros domínios do Japão (período Sengok
Angol -72.7 -37.8|1525 Wallmapu (mapuches independentes);1537 Wallmapu (mapuches independentes);1549 Wallmapu (mapuches independentes)
Viljandi 25.6 58.36|1525 Livônia (Ordem Teutônica);1537 Livônia (Ordem Teutônica);1549 Livônia (Ordem Teutônica)
Pärnu 24.5 58.39|1525 Bispado de Ösel-Wiek;1537 Bispado de Ösel-Wiek;1549 Bispado de Ösel-Wiek
Galle 80.22 6.06|1525 Reino de Kotte (aliado dos portugueses);1537 Reino de Kotte (aliado dos portugueses);1549 Reino de Kotte (aliado dos portugueses)
Amboina 128.18 -3.7|1525 Molucas (Ternate, Tidore e outros);1537 Molucas (Ternate, Tidore e outros);1549 Molucas (Ternate, Tidore e outros)
Breda_NL 4.78 51.59|1525 Países Baixos dos Habsburgo;1537 Países Baixos dos Habsburgo;1549 Países Baixos dos Habsburgo
Amsterdã 4.9 52.37|1525 Países Baixos dos Habsburgo;1537 Países Baixos dos Habsburgo;1549 Países Baixos dos Habsburgo
Semarang 110.42 -7.1|1525 Sultanato de Demak;1537 Sultanato de Demak;1549 Sultanato de Demak
Hyderabad-Sind 68.37 25.39|1525 Sind (dinastia Arghun);1537 Sind (dinastia Arghun);1549 Sind (dinastia Arghun)
Bergen_op_Zoom 4.29 51.49|1525 Países Baixos dos Habsburgo;1537 Países Baixos dos Habsburgo;1549 Países Baixos dos Habsburgo
Tashkent 69.25 41.3|1525 Tasquente (xaibânidas);1537 Tasquente (xaibânidas);1549 Tasquente (xaibânidas)
Yogyakarta 110.36 -7.8|1525 Sultanato de Demak;1537 Sultanato de Demak;1549 Sultanato de Demak
Mergui 98.6 12.44|1525 Reino de Ayutthaya (Sião);1537 Reino de Ayutthaya (Sião);1549 Reino de Ayutthaya (Sião)
Bayreuth 11.58 49.95|1525 Margraviato de Brandemburgo-Kulmbach;1537 Margraviato de Brandemburgo-Kulmbach;1549 Margraviato de Brandemburgo-Kulmbach
Bois-le-Duc 5.3 51.69|1525 Países Baixos dos Habsburgo;1537 Países Baixos dos Habsburgo;1549 Países Baixos dos Habsburgo
Gdańsk 18.65 54.35|1525 Reino da Polônia;1537 Reino da Polônia;1549 Reino da Polônia
Osorno -73.14 -40.57|1525 Wallmapu (mapuches independentes);1537 Wallmapu (mapuches independentes);1549 Wallmapu (mapuches independentes)
Mirandola 11.07 44.89|1525 Condado de Mirandola;1537 Condado de Mirandola;1549 Condado de Mirandola
Elbląg 19.4 54.15|1525 Reino da Polônia;1537 Reino da Polônia;1549 Reino da Polônia
Savanur 75.33 14.97|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Lassa 91.1 29.65|1525 Tibete (Rinpungpa);1537 Tibete (Rinpungpa);1549 Tibete (Rinpungpa)
Gingee 79.42 12.25|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Vellore 79.13 12.92|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Lhasa 91.1 29.65|1525 Tibete (Rinpungpa);1537 Tibete (Rinpungpa);1549 Tibete (Rinpungpa)
Vinnytsia 28.47 49.23|1525 Grão-Ducado da Lituânia;1537 Grão-Ducado da Lituânia;1549 Grão-Ducado da Lituânia
Kolar 78.13 13.14|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Pereiaslav 31.45 50.07|1525 Grão-Ducado da Lituânia;1537 Grão-Ducado da Lituânia;1549 Grão-Ducado da Lituânia
Chyhyryn 32.66 49.08|1525 Grão-Ducado da Lituânia;1537 Grão-Ducado da Lituânia;1549 Grão-Ducado da Lituânia
Bratslav 28.94 48.82|1525 Grão-Ducado da Lituânia;1537 Grão-Ducado da Lituânia;1549 Grão-Ducado da Lituânia
Bila_Tserkva 30.11 49.8|1525 Grão-Ducado da Lituânia;1537 Grão-Ducado da Lituânia;1549 Grão-Ducado da Lituânia
Kyiv 30.52 50.45|1525 Grão-Ducado da Lituânia;1537 Grão-Ducado da Lituânia;1549 Grão-Ducado da Lituânia
Poltava 34.55 49.59|1525 Grão-Ducado da Lituânia;1537 Grão-Ducado da Lituânia;1549 Grão-Ducado da Lituânia
Madras 80.27 13.08|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Gurramkonda 78.58 13.78|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Kadapa 78.82 14.47|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Arcot 79.33 12.9|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Montmédy 5.37 49.52|1525 Países Baixos dos Habsburgo;1537 Países Baixos dos Habsburgo;1549 Países Baixos dos Habsburgo
Ypres 2.88 50.85|1525 Países Baixos dos Habsburgo;1537 Países Baixos dos Habsburgo;1549 Países Baixos dos Habsburgo
Mangalore 74.86 12.88|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Minsk 27.57 53.9|1525 Grão-Ducado da Lituânia;1537 Grão-Ducado da Lituânia;1549 Grão-Ducado da Lituânia
Besançon 6.02 47.24|1525 Franco-Condado (Habsburgo);1537 Franco-Condado (Habsburgo);1549 Franco-Condado (Habsburgo)
Thanjavur 79.13 10.79|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Hofuf 49.58 25.38|1525 Tribos árabes;1537 Tribos árabes;1549 Tribos árabes
Luxemburgo 6.13 49.61|1525 Países Baixos dos Habsburgo;1537 Países Baixos dos Habsburgo;1549 Países Baixos dos Habsburgo
Ramanathapuram 78.83 9.37|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Nikopol 34.4 47.57|1525 Campos Selvagens (estepe);1537 Campos Selvagens (estepe);1549 Campos Selvagens (estepe)
Surat 72.83 21.2|1525 Sultanato de Guzerate;1537 Sultanato de Guzerate;1549 Sultanato de Guzerate
Bharuch 72.99 21.7|1525 Sultanato de Guzerate;1537 Sultanato de Guzerate;1549 Sultanato de Guzerate
Savannah -81.09 32.08|1525 Chefias mississipianas (Coosa e outras);1537 Chefias mississipianas (Coosa e outras);1549 Chefias mississipianas (Coosa e outras)
Pensacola -87.2 30.42|1525 None;1537 None;1549 None
Rajpipla 73.5 21.87|1525 Sultanato de Guzerate;1537 Sultanato de Guzerate;1549 Sultanato de Guzerate
Jaipur 75.79 26.91|1525 Reinos rajputes (Mewar, Marwar, Amber e ;1537 Reinos rajputes (Mewar, Marwar, Amber e ;1549 Reinos rajputes (Mewar, Marwar, Amber e 
Tiruchirappalli 78.7 10.8|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Karikal 79.83 10.92|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Mysore 76.64 12.3|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Bednur 75.03 13.82|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Gorkha 84.63 28.0|1525 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1537 Reinos Chaubisi (Lamjung, Tanahun, Palpa;1549 Reinos Chaubisi (Lamjung, Tanahun, Palpa
Chitradurga 76.4 14.23|1525 Império de Vijayanagara;1537 Império de Vijayanagara;1549 Império de Vijayanagara
Montgomery -86.3 32.38|1525 Chefias mississipianas (Coosa e outras);1537 Chefias mississipianas (Coosa e outras);1549 Chefias mississipianas (Coosa e outras)
Mendoza -68.84 -32.89|1525 Puelmapu (mapuches, ranqueles e tehuelch;1537 Puelmapu (mapuches, ranqueles e tehuelch;1549 Puelmapu (mapuches, ranqueles e tehuelch
Ferrara 11.62 44.84|1525 Ducado de Ferrara;1537 Ducado de Ferrara;1549 Ducado de Ferrara
Tobolsk 68.25 58.2|1525 Canato de Sibir;1537 Canato de Sibir;1549 Canato de Sibir
Akhaltsikhe 42.98 41.64|1525 Atabegado;1537 Atabegado;1549 Atabegado
Tasquente 69.24 41.3|1525 Tasquente;1537 Tasquente;1549 Tasquente
Burhanpur 76.23 21.31|1525 Sultanato de Kha;1537 Sultanato de Kha;1549 Sultanato de Kha
Ratnapura 80.4 6.68|1525 Reino de Sit;1537 Reino de Sit;1549 Reino de Sit
Huế 107.59 16.46|1525 Đại Việt (din;1537 Đại Việt (din;1549 Đại Việt (din
Odawara 139.15 35.26|1525 Clã Hōjō;1537 Clã Hōjō;1549 Clã Hōjō
Kagoshima 130.56 31.6|1525 Clã Shimazu;1537 Clã Shimazu;1549 Clã Shimazu
Timbuctu -3.0 16.77|1525 Império Songai;1537 Império Songai;1549 Império Songai
Luanda 13.24 -8.84|1525 Reino do Congo;1537 Reino do Congo;1549 Reino do Congo
San_Luis_Potosí -100.98 22.15|1525 Grande Chich;1537 Grande Chich;1549 Grande Chich
Aquisgrano_Rheinberg 6.6 51.55|1525 Eleitorado de Col;1537 Eleitorado de Col;1549 Eleitorado de Col
Göttingen 9.93 51.53|1525 Principado de Cal;1537 Principado de Cal;1549 Principado de Cal
Osterode 10.25 51.73|1525 Principado de Gru;1537 Principado de Gru;1549 Principado de Gru
Rheinberg 6.6 51.55|1525 Eleitorado de Colônia;1537 Eleitorado de Colônia;1549 Eleitorado de Colônia
Erivã 44.51 40.18|1525 Pérsia;1537 Pérsia;1549 Pérsia
Ahmadnagar 74.74 19.1|1525 Sultanato de Ahmadnagar;1537 Sultanato de Ahmadnagar;1549 Sultanato de Ahmadnagar
Guwahati 91.74 26.14|1525 Reino Koch (Kamata);1537 Reino Koch (Kamata);1549 Reino Koch (Kamata)
Hetu_Ala 124.87 41.7|1525 Tribos jurchéns;1537 Tribos jurchéns;1549 Tribos jurchéns
Kapan 46.41 39.2|1525 Pérsia;1537 Pérsia;1549 Pérsia
Derbent 48.29 42.06|1525 Pérsia;1537 Pérsia;1549 Pérsia
Hanôver 9.73 52.37|1525 Principado de Calenberg-Göttingen;1537 Principado de Calenberg-Göttingen;1549 Principado de Calenberg-Göttingen
Bogor 106.8 -6.6|1525 Reino da Sunda (Pajajaran);1537 Reino da Sunda (Pajajaran);1549 Reino da Sunda (Pajajaran)
Olivença -7.1 38.68|1525 Reino de Portugal;1537 Reino de Portugal;1549 Reino de Portugal
Fort-Dauphin 46.98 -25.0|1525 Povos e chefias de Madagascar;1537 Povos e chefias de Madagascar;1549 Povos e chefias de Madagascar
Cooch_Behar 89.45 26.32|1525 Reino Koch (Kamata);1537 Reino Koch (Kamata);1549 Reino Koch (Kamata)
Santa_Fé -105.94 35.69|1525 Pewa;1537 Pewa;1549 Pewa
Québec -71.21 46.81|1525 Caçadores-coletores da floresta subártic;1537 Caçadores-coletores da floresta subártic;1549 Caçadores-coletores da floresta subártic
Kumasi -1.62 6.69|1525 Estados acãs do interior;1537 Estados acãs do interior;1549 Estados acãs do interior
Kuwait 47.98 29.37|1525 Costa do Cuaite (tribo Bani Khalid);1537 Costa do Cuaite (tribo Bani Khalid);1549 Costa do Cuaite (tribo Bani Khalid)
Tóquio 139.69 35.69|1525 Clã Hōjō (Kantō);1537 Clã Hōjō (Kantō);1549 Clã Hōjō (Kantō)
El_Fasher 25.35 13.63|1525 Reino Tunjur (Darfur);1537 Reino Tunjur (Darfur);1549 Reino Tunjur (Darfur)
Abomei 1.99 7.19|1525 Chefias do planalto de Abomé;1537 Chefias do planalto de Abomé;1549 Chefias do planalto de Abomé
Port_of_Spain -61.51 10.65|1525 Trinidad (povos indígenas;1537 Trinidad (povos indígenas;1549 Trinidad (povos indígenas
Edimburgo -3.19 55.95|1525 Reino da Esc;1537 Reino da Esc;1549 Reino da Esc
Londres -0.13 51.5|1525 Reino da Ing;1537 Reino da Ing;1549 Reino da Ing
Vercelli 8.42 45.32|1525 Ducado de Sab;1537 Ducado de Sab;1549 Ducado de Sab
Urbino 12.64 43.73|1525 Ducado de Urb;1537 Ducado de Urb;1549 Ducado de Urb
Barcelona 2.15 41.4|1525 Espanha;1537 Espanha;1549 Espanha
Visby 18.3 57.63|1525 Dinamarca-N;1537 Dinamarca-N;1549 Dinamarca-N
Heidelberg 8.69 49.41|1525 Eleitorado do Pal;1537 Eleitorado do Pal;1549 Eleitorado do Pal
Munique 11.58 48.14|1525 Ducado da Bav;1537 Ducado da Bav;1549 Ducado da Bav
Donauwörth 10.78 48.72|1525 Cidade Livre de Don;1537 Cidade Livre de Don;1549 Cidade Livre de Don
Düsseldorf 6.78 51.23|1525 Ducados de J;1537 Ducados de J;1549 Ducados de J
Cleves 6.14 51.79|1525 Ducados de J;1537 Ducados de J;1549 Ducados de J
Königsberg 20.6 54.7|1525 Ducado da Prússia (feudo;1537 Ducado da Prússia (feudo;1549 Ducado da Prússia (feudo
Ardabil 48.29 38.25|1525 Pérsia;1537 Pérsia;1549 Pérsia
Ormuz 56.46 27.09|1525 Ormuz (P;1537 Ormuz (P;1549 Ormuz (P
Asirgarh 76.29 21.47|1525 Sultanato de Kha;1537 Sultanato de Kha;1549 Sultanato de Kha
Daulatabad 75.21 19.94|1525 Sultanato de Ahm;1537 Sultanato de Ahm;1549 Sultanato de Ahm
Bidar 77.52 17.91|1525 Sultanato de Bidar;1537 Sultanato de Bidar;1549 Sultanato de Bidar
Agartala 91.28 23.83|1525 Reino de Trip;1537 Reino de Trip;1549 Reino de Trip
Shigatse 88.88 29.27|1525 Tibete;1537 Tibete;1549 Tibete
Shenyang 123.43 41.8|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Tainan 120.2 23.0|1525 Povos indígenas de T/Povos aborígenes;1537 Povos indígenas de T/Povos aborígenes;1549 Povos indígenas de T/Povos aborígenes
Cirebon 108.56 -6.71|1525 Sultanato de Cir;1537 Sultanato de Cir;1549 Sultanato de Cir
Benguela 13.4 -12.58|1525 Povos bantos;1537 Povos bantos;1549 Povos bantos
Mossuril 40.6 -14.95|1525 Moçambique;1537 Moçambique;1549 Moçambique
Arguim -16.45 20.6|1525 Arguim (P;1537 Arguim (P;1549 Arguim (P
Yeniseysk 92.17 58.45|1525 Povos da Sibéria (evenques, iacutos, sam;1537 Povos da Sibéria (evenques, iacutos, sam;1549 Povos da Sibéria (evenques, iacutos, sam
Marraquexe_45 -7.99 31.63|1525 Sultanato Saadiano (Marrocos);1537 Sultanato Saadiano (Marrocos);1549 Sultanato Saadiano (Marrocos)
Annapolis_Royal -65.4 44.75|1525 Mi'kma'ki (mi'kmaq);1537 Mi'kma'ki (mi'kmaq);1549 Mi'kma'ki (mi'kmaq)
Port-de-Paix -72.83 19.92|1525 Santo Domingo (Espanha);1537 Santo Domingo (Espanha);1549 Santo Domingo (Espanha)
Port_Royal_Acádia -65.5 44.75|1525 Mi'kma'ki (mi'kmaq);1537 Mi'kma'ki (mi'kmaq);1549 Mi'kma'ki (mi'kmaq)
Port_Royal -65.5 44.75|1525 Mi'kma'ki (mi'kmaq);1537 Mi'kma'ki (mi'kmaq);1549 Mi'kma'ki (mi'kmaq)
Marrakech -7.99 31.63|1525 Sultanato Saadiano (Marrocos);1537 Sultanato Saadiano (Marrocos);1549 Sultanato Saadiano (Marrocos)
Cap-Haïtien -72.2 19.76|1525 Santo Domingo (Espanha);1537 Santo Domingo (Espanha);1549 Santo Domingo (Espanha)
Porto_Príncipe -72.34 18.54|1525 Santo Domingo (Espanha);1537 Santo Domingo (Espanha);1549 Santo Domingo (Espanha)
Sulzbach 11.75 49.5|1525 Ducado do Palatinado-Neuburgo;1537 Ducado do Palatinado-Neuburgo;1549 Ducado do Palatinado-Neuburgo
Berlim 13.4 52.52|1525 Eleitorado de Brandemburgo;1537 Eleitorado de Brandemburgo;1549 Eleitorado de Brandemburgo
Georgetown -58.16 6.81|1525 Povos indígenas;1537 Povos indígenas;1549 Povos indígenas
Fushun 123.92 41.87|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Bone 120.25 -4.54|1525 Reino de Bone;1537 Reino de Bone;1549 Reino de Bone
Frankenthal 8.35 49.53|1525 Eleitorado do Pal;1537 Eleitorado do Pal;1549 Eleitorado do Pal
Amberg 11.86 49.44|1525 Eleitorado do Palatinado;1537 Eleitorado do Palatinado;1549 Eleitorado do Palatinado
Mogúncia 8.27 50.0|1525 Eleitorado de Mog;1537 Eleitorado de Mog;1549 Eleitorado de Mog
Würzburg 9.93 49.79|1525 Principado-Bispado de W;1537 Principado-Bispado de W;1549 Principado-Bispado de W
Magdeburgo 11.63 52.13|1525 Arcebispado de Mag;1537 Arcebispado de Mag;1549 Arcebispado de Mag
Wismar 11.46 53.89|1525 Ducado de Meck;1537 Ducado de Meck;1549 Ducado de Meck
Güstrow 12.18 53.8|1525 Ducado de Meck;1537 Ducado de Meck;1549 Ducado de Meck
Bremervörde 9.14 53.48|1525 Príncipe-Arc;1537 Príncipe-Arc;1549 Príncipe-Arc
Aarhus 10.15 56.16|1525 Dinamarca-N;1537 Dinamarca-N;1549 Dinamarca-N
Nancy 6.18 48.69|1525 Ducado da Lorena;1537 Ducado da Lorena;1549 Ducado da Lorena
La_Rochelle -1.15 46.16|1525 Reino da França;1537 Reino da França;1549 Reino da França
Sondrio 9.87 46.17|1525 República das Três Ligas (Grisões);1537 República das Três Ligas (Grisões);1549 República das Três Ligas (Grisões)
Klaipėda 21.13 55.71|1525 Ducado da Prússia;1537 Ducado da Prússia;1549 Ducado da Prússia
Mossul 43.13 36.34|1525 Império Oto;1537 Império Oto;1549 Império Oto
Pune 73.86 18.52|1525 Sultanato de Ahm;1537 Sultanato de Ahm;1549 Sultanato de Ahm
Tsaparang 79.67 31.48|1525 Reino de Guge;1537 Reino de Guge;1549 Reino de Guge
Kaiyuan 124.04 42.54|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Jinzhou 121.13 41.1|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Keelung 121.74 25.13|1525 Povos indígenas de T/Povos aborígenes;1537 Povos indígenas de T/Povos aborígenes;1549 Povos indígenas de T/Povos aborígenes
Ilha_de_Moçambique 40.72 -15.03|1525 *;1537 *;1549 *
Plymouth_MA -70.67 41.96|1525 Povos algonquinos do litoral (powhatans,;1537 Povos algonquinos do litoral (powhatans,;1549 Povos algonquinos do litoral (powhatans,
Boston -71.06 42.36|1525 Povos algonquinos do litoral (powhatans,;1537 Povos algonquinos do litoral (powhatans,;1549 Povos algonquinos do litoral (powhatans,
Nova_Amsterdã -73.98 40.75|1525 Lenapes;1537 Lenapes;1549 Lenapes
Yakutsk 129.73 62.03|1525 Povos da Sibéria (evenques, iacutos, sam;1537 Povos da Sibéria (evenques, iacutos, sam;1549 Povos da Sibéria (evenques, iacutos, sam
Azov 39.42 47.11|1525 Azov (fort;1537 Azov (fort;1549 Azov (fort
Landau 8.12 49.2|1525 Cidade Livre de Land;1537 Cidade Livre de Land;1549 Cidade Livre de Land
Quilengues 14.08 -14.08|1525 Povos bantos;1537 Povos bantos;1549 Povos bantos
Caconda 15.06 -13.74|1525 Povos bantos;1537 Povos bantos;1549 Povos bantos
Colmar 7.36 48.08|1525 Alsácia (bispado de Estrasburgo, Décapol;1537 Alsácia (bispado de Estrasburgo, Décapol;1549 Alsácia (bispado de Estrasburgo, Décapol
Philippsburg 8.45 49.23|1525 Principado-Bispado de Esp;1537 Principado-Bispado de Esp;1549 Principado-Bispado de Esp
Tobago -60.7 11.23|1525 Tobago (caribes);1537 Tobago (caribes);1549 Tobago (caribes)
Erfurt 11.03 50.98|1525 Cidade de E;1537 Cidade de E;1549 Cidade de E
Mannheim 8.47 49.49|1525 Eleitorado do Palatinado;1537 Eleitorado do Palatinado;1549 Eleitorado do Palatinado
Saarbrücken 7.0 49.24|1525 Condados de Nassau;1537 Condados de Nassau;1549 Condados de Nassau
Nova_York -73.95 40.72|1525 Lenapes;1537 Lenapes;1549 Lenapes
Braunau 13.04 48.26|1525 Ducado da Baviera;1537 Ducado da Baviera;1549 Ducado da Baviera
Montreal_ -73.6 45.5|1525 Caçadores-coletores da floresta subártic;1537 Caçadores-coletores da floresta subártic;1549 Caçadores-coletores da floresta subártic
Yining 81.33 43.92|1525 Oirates (dörbetes, torgutes, khoshut e z;1537 Oirates (dörbetes, torgutes, khoshut e z;1549 Oirates (dörbetes, torgutes, khoshut e z
Emden 7.21 53.37|1525 Condado da Frísia Oriental;1537 Condado da Frísia Oriental;1549 Condado da Frísia Oriental
Frankfurt 8.68 50.11|1525 Cidade Livre;1537 Cidade Livre;1549 Cidade Livre
Urumqi 87.6 43.8|1525 Oirates (dörbetes, torgutes, khoshut e z;1537 Oirates (dörbetes, torgutes, khoshut e z;1549 Oirates (dörbetes, torgutes, khoshut e z
Montreal -73.57 45.5|1525 Caçadores-coletores da floresta subártic;1537 Caçadores-coletores da floresta subártic;1549 Caçadores-coletores da floresta subártic
Elista 44.27 46.31|1525 Grande Horda Nogai;1537 Grande Horda Nogai;1549 Grande Horda Nogai
Pointe-à-Pitre -61.53 16.24|1525 Caribes;1537 Caribes;1549 Caribes
Kinmen 118.37 24.45|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Hong_Kong 114.15 22.35|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Palembang 104.75 -2.98|1525 Reino de Palembang;1537 Reino de Palembang;1549 Reino de Palembang
Guastalla 10.65 44.92|1525 Condado de Gua;1537 Condado de Gua;1549 Condado de Gua
Halberstadt 11.05 51.9|1525 Principado-Bispado de Halb;1537 Principado-Bispado de Halb;1549 Principado-Bispado de Halb
Mascate 58.55 23.6|1525 Mascate e pra;1537 Mascate e pra;1549 Mascate e pra
Nashik 73.79 20.0|1525 Sultanato de Ahm;1537 Sultanato de Ahm;1549 Sultanato de Ahm
Hyderabad 78.47 17.38|1525 Sultanato de Gol;1537 Sultanato de Gol;1549 Sultanato de Gol
Granada -61.68 12.12|1525 Granada (car;1537 Granada (car;1549 Granada (car
Ceuta -5.32 35.888|1525 Ceuta (P;1537 Ceuta (P;1549 Ceuta (P
Dege 98.58 31.81|1525 Kham;1537 Kham;1549 Kham
Kunming 102.71 25.05|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Guiyang 106.7 26.6|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Guilin 110.28 25.28|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Zhoushan 122.1 30.05|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Xiamen_45 118.1 24.5|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Santa_Cruz_45 -64.75 17.73|1525 None;1537 None;1549 None
Xiamen 118.1 24.47|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Raigad 73.44 18.23|1525 Sultanato de Ahmadnaga;1537 Sultanato de Ahmadnaga;1549 Sultanato de Ahmadnaga
Santa_Cruz -64.75 17.73|1525 None;1537 None;1549 None
Tânger -5.81 35.78|1525 Tânger (Port;1537 Tânger (Port;1549 Tânger (Port
Porto_Longone 10.4 42.77|1525 Espanha;1537 Espanha;1549 Espanha
Bremen_Stade 9.47 53.6|1525 Príncipe-Arcebispado d;1537 Príncipe-Arcebispado d;1549 Príncipe-Arcebispado d
Nizhnekolymsk 160.9 68.5|1525 Povos da Sibéria (even;1537 Povos da Sibéria (even;1549 Povos da Sibéria (even
Xining 101.77 36.62|1525 Dinastia Ming;1537 Dinastia Ming;1549 Dinastia Ming
Golmud 94.9 36.4|1525 Kokonor (mongóis);1537 Kokonor (mongóis);1549 Kokonor (mongóis)
Castries -60.99 14.01|1525 Caribes;1537 Caribes;1549 Caribes
Richmond -77.44 37.54|1525 Povos algonquinos do l;1537 Povos algonquinos do l;1549 Povos algonquinos do l
Aberdeen -2.15 57.15|1525 Reino da Esc;1537 Reino da Esc;1549 Reino da Esc
Inverness -4.25 57.47|1525 Reino da Esc;1537 Reino da Esc;1549 Reino da Esc
Orange 4.81 44.14|1525 Principado de Or;1537 Principado de Or;1549 Principado de Or
Copenhague_45 12.53 55.67|1525 Dinamarca-N;1537 Dinamarca-N;1549 Dinamarca-N
Malmö 13.05 55.58|1525 Dinamarca-N;1537 Dinamarca-N;1549 Dinamarca-N
Trondheim 10.4 63.4|1525 Dinamarca-N;1537 Dinamarca-N;1549 Dinamarca-N
Chita 113.5 52.05|1525 Transba;1537 Transba;1549 Transba
Ha_Tinh 105.88 18.34|1525 Đại Việt (d;1537 Đại Việt (d;1549 Đại Việt (d
Nha_Trang 109.17 12.25|1525 Champa (K;1537 Champa (K;1549 Champa (K
Cidade_do_Cabo 18.45 -33.95|1525 Povos cois;1537 Povos cois;1549 Povos cois
Kingston_Jamaica -76.8 18.02|1525 Jamaica (Es;1537 Jamaica (Es;1549 Jamaica (Es
Paramaribo -55.2 5.82|1525 Povos da Gui;1537 Povos da Gui;1549 Povos da Gui
Erie_PA -80.08 42.1|1525 Eries;1537 Eries;1549 Eries
Melilla -2.945 35.285|1525 Espanha;1537 Espanha;1549 Espanha
Nerchinsk 116.55 51.98|1525 Transbai;1537 Transbai;1549 Transbai
Caiena -52.33 4.92|1525 Povos da Gui;1537 Povos da Gui;1549 Povos da Gui
Perth -3.43 56.4|1525 Reino da Esc;1537 Reino da Esc;1549 Reino da Esc
Saint-Louis -16.5 16.03|1525 Povos e che;1537 Povos e che;1549 Povos e che
Skradin 15.93 43.82|1525 Império Oto;1537 Império Oto;1549 Império Oto
Zadar 15.23 44.12|1525 República de V;1537 República de V;1549 República de V
Heraclião 25.13 35.33|1525 República de V;1537 República de V;1549 República de V
Chania 24.02 35.5|1525 Império Oto;1537 Império Oto;1549 Império Oto
Dinant 4.92 50.255|1525 Principado-Bispado de L;1537 Principado-Bispado de L;1549 Principado-Bispado de L
Estrasburgo 7.75 48.58|1525 Cidade Livre;1537 Cidade Livre;1549 Cidade Livre
Zweibrücken 7.36 49.25|1525 Ducado do Pal;1537 Ducado do Pal;1549 Ducado do Pal
Halle 11.97 51.48|1525 Arcebispado;1537 Arcebispado;1549 Arcebispado
Brunsvique 10.52 52.27|1525 Cidade de B;1537 Cidade de B;1549 Cidade de B
Oldenburg 8.21 53.14|1525 Condado de Old;1537 Condado de Old;1549 Condado de Old
Neuburg 11.18 48.73|1525 Ducado do Palatinado-Neu;1537 Ducado do Palatinado-Neu;1549 Ducado do Palatinado-Neu
Khotyn 26.49 48.51|1525 Principado da Mol;1537 Principado da Mol;1549 Principado da Mol
Hualien 121.55 23.98|1525 Povos indígenas de T;1537 Povos indígenas de T;1549 Povos indígenas de T
Kashgar 75.99 39.47|1525 Canato de Y;1537 Canato de Y;1549 Canato de Y
Hami 93.5 42.8|1525 Canato de Y;1537 Canato de Y;1549 Canato de Y
Chittagong 91.83 22.35|1525 Reino de Mrauk;1537 Reino de Mrauk;1549 Reino de Mrauk
Cochim 76.26 9.95|1525 Praças port;1537 Praças port;1549 Praças port
Quilon 76.6 8.9|1525 Praças port;1537 Praças port;1549 Praças port
Guam 144.79 13.45|1525 Guam (c;1537 Guam (c;1549 Guam (c
Filadélfia -75.17 39.98|1525 Lenapes;1537 Lenapes;1549 Lenapes
Cafayate -65.98 -26.07|1525 Vales;1537 Vales;1549 Vales
Ayawaso -0.28 5.68|1525 Reino de Acra;1537 Reino de Acra;1549 Reino de Acra
Pungo_Andongo 15.58 -9.67|1525 Reino do Nd;1537 Reino do Nd;1549 Reino do Nd
Bulawayo 28.58 -20.15|1525 Reino de Butua;1537 Reino de Butua;1549 Reino de Butua
Pristina 21.17 42.66|1525 Império Otomano;1537 Império Otomano;1549 Império Otomano
Podgorica 19.26 42.44|1525 Império Otomano;1537 Império Otomano;1549 Império Otomano
São_Tomé_de_Meliapor 80.25 13.02|1525 São Tomé de Meliapor (Portugal;1537 São Tomé de Meliapor (Portugal;1549 São Tomé de Meliapor (Portugal
Sarajevo 18.41 43.86|1525 Império Oto;1537 Império Oto;1549 Império Oto
Mostar 17.81 43.34|1525 Império Oto;1537 Império Oto;1549 Império Oto
Split 16.45 43.52|1525 República de Ven;1537 República de Ven;1549 República de Ven
Dubrovnik 18.1 42.65|1525 República de Rag;1537 República de Rag;1549 República de Rag
Lefkada 20.7 38.75|1525 Império Oto;1537 Império Oto;1549 Império Oto
Corfu 19.9 39.6|1525 República de Ven;1537 República de Ven;1549 República de Ven
Tessalônica 22.95 40.65|1525 Império Oto;1537 Império Oto;1549 Império Oto
Iași 27.59 47.16|1525 Principado da Mol;1537 Principado da Mol;1549 Principado da Mol
Bucareste 26.1 44.43|1525 Principado da Val;1537 Principado da Val;1549 Principado da Val
Abakan 91.4 53.7|1525 Quirguizes;1537 Quirguizes;1549 Quirguizes
Urga 106.9 47.92|1525 Mongóis;1537 Mongóis;1549 Mongóis
Madri -3.7 40.42|1525 Espanha;1537 Espanha;1549 Espanha
Isfahan 51.67 32.65|1525 Pérsia;1537 Pérsia;1549 Pérsia
Saigon 106.7 10.78|1525 Reino do Camb;1537 Reino do Camb;1549 Reino do Camb
Nojpetén -89.89 16.93|1525 Reino Itzá;1537 Reino Itzá;1549 Reino Itzá
Havana -82.38 23.13|1525 Cuba/Capitania;1537 Cuba/Capitania;1549 Cuba/Capitania
Hotin 26.49 48.51|1525 Principado da Moldávia;1537 Principado da Moldávia;1549 Principado da Moldávia
Lêucade 20.7 38.83|1525 Império Oto;1537 Império Oto;1549 Império Oto
Machilipatnam 81.14 16.19|1525 Sultanato de Gol;1537 Sultanato de Gol;1549 Sultanato de Gol
Hyderabad_Decão 78.47 17.38|1525 Sultanato de Gol;1537 Sultanato de Gol;1549 Sultanato de Gol
Petropavlovsk-Kamchatski 158.65 53.02|1525 Itelmenes;1537 Itelmenes;1549 Itelmenes
Bencoolen 102.26 -3.8|1525 Sumatra;1537 Sumatra;1549 Sumatra
Lexington -84.5 38.04|1525 Vale do Ohio;1537 Vale do Ohio;1549 Vale do Ohio
Columbus -83.0 39.96|1525 Vale do Ohio;1537 Vale do Ohio;1549 Vale do Ohio
Barcelonnette 6.65 44.39|1525 Ducado de Sab;1537 Ducado de Sab;1549 Ducado de Sab
Finale 8.34 44.17|1525 Espanha;1537 Espanha;1549 Espanha
Cagliari 9.11 39.22|1525 Espanha;1537 Espanha;1549 Espanha
Palermo 13.36 38.12|1525 Espanha;1537 Espanha;1549 Espanha
Liège 5.57 50.64|1525 Principado-Bispado de Liège;1537 Principado-Bispado de Liège;1549 Principado-Bispado de Liège
Celle 10.08 52.62|1525 Principado de Lun;1537 Principado de Lun;1549 Principado de Lun
Kiel 10.13 54.32|1525 Ducado de Hol;1537 Ducado de Hol;1549 Ducado de Hol
Quedlinburg 11.15 51.79|1525 Estados men;1537 Estados men;1549 Estados men
Nordhausen 10.79 51.5|1525 Estados men;1537 Estados men;1549 Estados men
Mahón 4.26 39.88|1525 Espanha;1537 Espanha;1549 Espanha
Vyborg 28.73 60.71|1525 Suécia;1537 Suécia;1549 Suécia
Turku 22.27 60.45|1525 Suécia;1537 Suécia;1549 Suécia
Estocolmo 18.07 59.33|1525 Suécia;1537 Suécia;1549 Suécia
Luang_Prabang 102.14 19.89|1525 Reino de Lan;1537 Reino de Lan;1549 Reino de Lan
Paramushir 155.8 50.35|1525 Ainus;1537 Ainus;1549 Ainus
Simushir 152.0 47.0|1525 Ainus;1537 Ainus;1549 Ainus
Kunashir 145.9 44.15|1525 Ainus;1537 Ainus;1549 Ainus
Sassari 8.56 40.73|1525 Espanha;1537 Espanha;1549 Espanha
Bari 16.87 41.1|1525 Espanha;1537 Espanha;1549 Espanha
Orbetello 11.21 42.46|1525 Espanha;1537 Espanha;1549 Espanha
Helsinque 24.94 60.17|1525 Suécia;1537 Suécia;1549 Suécia
Savonlinna 28.88 61.87|1525 Suécia;1537 Suécia;1549 Suécia
Kythira 23.0 36.2|1525 República de Ven;1537 República de Ven;1549 República de Ven
Nassau -77.35 25.06|1525 Bahamas;1537 Bahamas;1549 Bahamas
Ha_Tien 104.49 10.38|1525 Reino do Cam;1537 Reino do Cam;1549 Reino do Cam
Champasak 105.87 14.89|1525 Reino de Lan;1537 Reino de Lan;1549 Reino de Lan
Anadyr 177.0 64.8|1525 Chukotka;1537 Chukotka;1549 Chukotka
Barnaul 83.77 53.35|1525 Altai;1537 Altai;1549 Altai
Iqaluit -68.52 63.75|1525 Inuítes;1537 Inuítes;1549 Inuítes
Kuujjuaq -68.4 58.1|1525 Innus;1537 Innus;1549 Innus
Corte 9.15 42.31|1525 República de Gên;1537 República de Gên;1549 República de Gên
Hanau 8.92 50.13|1525 Condado de Han;1537 Condado de Han;1549 Condado de Han
Kragujevac 20.92 44.02|1525 Império Oto;1537 Império Oto;1549 Império Oto
Craiova 23.8 44.32|1525 Principado da Val;1537 Principado da Val;1549 Principado da Val
Imotski 17.21 43.45|1525 Império Oto;1537 Império Oto;1549 Império Oto
San_Sebastián -1.98 43.32|1525 Reino da Esp/Espanha;1537 Reino da Esp/Espanha;1549 Reino da Esp/Espanha
Rasht 49.58 37.28|1525 Pérsia;1537 Pérsia;1549 Pérsia
Shiraz 52.54 29.6|1525 Pérsia;1537 Pérsia;1549 Pérsia
Teerã 51.40 35.69|1525 Pérsia;1537 Pérsia;1549 Pérsia
Kerman 57.08 30.28|1525 Pérsia;1537 Pérsia;1549 Pérsia
Gorgan 54.44 36.84|1525 Pérsia;1537 Pérsia;1549 Pérsia
Trivandrum 76.94 8.52|1525 Reino de Ven;1537 Reino de Ven;1549 Reino de Ven
Sambalpur 83.97 21.47|1525 Reino de Sam;1537 Reino de Sam;1549 Reino de Sam
Balangir 83.49 20.72|1525 Reino de Sam;1537 Reino de Sam;1549 Reino de Sam
Bhawanipatna 83.16 19.91|1525 Reino de Kal;1537 Reino de Kal;1549 Reino de Kal
Petropavl 69.15 54.0|1525 Canato Caz/Czar;1537 Canato Caz/Czar;1549 Canato Caz/Czar
Aktobe 57.2 50.28|1525 Canato Caz;1537 Canato Caz;1549 Canato Caz
Vĩnh_Long 105.97 10.25|1525 Reino do Cam;1537 Reino do Cam;1549 Reino do Cam
Cần_Thơ 105.78 10.04|1525 Reino do Cam;1537 Reino do Cam;1549 Reino do Cam
Ouidah 2.09 6.4|1525 Reino de Uid;1537 Reino de Uid;1549 Reino de Uid
Allada 2.15 6.66|1525 Reino de All;1537 Reino de All;1549 Reino de All
Nsawam -0.35 5.81|1525 Reino de Akw;1537 Reino de Akw;1549 Reino de Akw
Labé -12.28 11.32|1525 Povos;1537 Povos;1549 Povos
Tiberíades 35.53 32.79|1525 Império Oto;1537 Império Oto;1549 Império Oto
Riad 46.72 24.63|1525 Tribos;1537 Tribos;1549 Tribos
Natchez -91.4 31.56|1525 Natchez;1537 Natchez;1549 Natchez
Vila_Boa_de_Goiás -50.14 -15.93|1525 Povos;1537 Povos;1549 Povos
Nuuk -51.74 64.18|1525 Groenlândia (in;1537 Groenlândia (in;1549 Groenlândia (in
Swellendam 20.44 -34.02|1525 Povos coi;1537 Povos coi;1549 Povos coi
Bakhchysarai 33.86 44.75|1525 Canato da Crim;1537 Canato da Crim;1549 Canato da Crim
Merv 61.83 37.6|1525 Pérsia/Tribos;1537 Pérsia/Tribos;1549 Pérsia/Tribos
Nagpur 79.09 21.15|1525 Reino de Deo;1537 Reino de Deo;1549 Reino de Deo
Kottayam 76.52 9.59|1525 Principados do c;1537 Principados do c;1549 Principados do c
Katmandu 85.32 27.71|1525 Reinos Malla;1537 Reinos Malla;1549 Reinos Malla
Ras_al-Khaimah 55.96 25.78|1525 Xeicados;1537 Xeicados;1549 Xeicados
Acre 35.08 32.93|1525 Império Oto;1537 Império Oto;1549 Império Oto
Haifa 34.99 32.82|1525 Império Oto;1537 Império Oto;1549 Império Oto
Cairo 31.24 30.04|1525 Egito/Império Oto;1537 Egito/Império Oto;1549 Egito/Império Oto
Girga 31.89 26.34|1525 Egito/Império Oto;1537 Egito/Império Oto;1549 Egito/Império Oto
Bucara 64.42 39.77|1525 Canato de Buk;1537 Canato de Buk;1549 Canato de Buk
Kyzylorda 65.5 44.85|1525 Baixo Syr;1537 Baixo Syr;1549 Baixo Syr
Kyebi -0.55 6.17|1525 Estados ak;1537 Estados ak;1549 Estados ak
Rio_Grande -52.1 -32.03|1525 Povos/Charrua/Minuano;1537 Povos/Charrua/Minuano;1549 Povos/Charrua/Minuano
Nioro -9.59 15.23|1525 Povos/Tribos;1537 Povos/Tribos;1549 Povos/Tribos
Porto_Alegre -51.23 -30.03|1525 Povos;1537 Povos;1549 Povos
Baikonur 63.38 45.98|1525 Baixo Syr;1537 Baixo Syr;1549 Baixo Syr
Hetauda 85.03 27.43|1525 Reino de Makw;1537 Reino de Makw;1549 Reino de Makw
Syracuse -76.15 43.05|1525 Confederação Haud;1537 Confederação Haud;1549 Confederação Haud
Echota -84.2 35.5|1525 Nação Cher;1537 Nação Cher;1549 Nação Cher
Victoria_SC 55.45 -4.62|1525 */-;1537 */-;1549 */-
Port_Stanley -59.79 -51.52|1525 */-/Ilhas Mal;1537 */-/Ilhas Mal;1549 */-/Ilhas Mal
Mulhouse 7.34 47.75|1525 República de Mulhouse;1537 República de Mulhouse;1549 República de Mulhouse
Veneza 12.33 45.44|1525 República de Ven;1537 República de Ven;1549 República de Ven
Lucca 10.5 43.84|1525 República de Luc;1537 República de Luc;1549 República de Luc
Roma 12.48 41.89|1525 Estados Papais;1537 Estados Papais;1549 Estados Papais
Berna 7.45 46.95|1525 Antiga Conf;1537 Antiga Conf;1549 Antiga Conf
Salzburgo 13.04 47.8|1525 Principado-Arce;1537 Principado-Arce;1549 Principado-Arce
Nuremberg 11.08 49.45|1525 Cidade Livre Imperial de Nur;1537 Cidade Livre Imperial de Nur;1549 Cidade Livre Imperial de Nur
Hamburgo 10.0 53.55|1525 Cidade Livre;1537 Cidade Livre;1549 Cidade Livre
Douglas -4.48 54.15|1525 Senhorio de Man;1537 Senhorio de Man;1549 Senhorio de Man
Cetinje 18.92 42.39|1525 Príncipe-Bispado de Mon;1537 Príncipe-Bispado de Mon;1549 Príncipe-Bispado de Mon
Kherson 32.61 46.64|1525 Canato da Cri/Sich/Império Oto;1537 Canato da Cri/Sich/Império Oto;1549 Canato da Cri/Sich/Império Oto
Istambul 28.98 41.01|1525 Império Oto;1537 Império Oto;1549 Império Oto
Melitopol 35.37 46.85|1525 Canato da Cri;1537 Canato da Cri;1549 Canato da Cri
Kutaisi 42.7 42.25|1525 Reino de Ime;1537 Reino de Ime;1549 Reino de Ime
Damasco 36.29 33.51|1525 Império Oto;1537 Império Oto;1549 Império Oto
Jerusalém 35.23 31.78|1525 Império Oto;1537 Império Oto;1549 Império Oto
Meca 39.82 21.42|1525 Xerifado de Meca;1537 Xerifado de Meca;1549 Xerifado de Meca
Leh 77.58 34.16|1525 Reino de Lad;1537 Reino de Lad;1549 Reino de Lad
Bhuj 69.67 23.25|1525 Reino de Kut;1537 Reino de Kut;1549 Reino de Kut
Ranchi 85.33 23.36|1525 Chefias;1537 Chefias;1549 Chefias
Jabalpur 79.95 23.17|1525 Reino de Gar;1537 Reino de Gar;1549 Reino de Gar
Jagdalpur 82.02 19.08|1525 Reino de Bas;1537 Reino de Bas;1549 Reino de Bas
Jumla 82.18 29.27|1525 Reinos Bai;1537 Reinos Bai;1549 Reinos Bai
Almora 79.66 29.6|1525 Reino de Kum;1537 Reino de Kum;1549 Reino de Kum
Imphal 93.94 24.81|1525 Reino de Man;1537 Reino de Man;1549 Reino de Man
Bangcoc 100.5 13.75|1525 Reino de Ayu;1537 Reino de Ayu;1549 Reino de Ayu
Patani 101.27 6.87|1525 Reino de Ayu/Sultanato de Pat;1537 Reino de Ayu/Sultanato de Pat;1549 Reino de Ayu/Sultanato de Pat
Phnom_Penh 104.92 11.56|1525 Reino do Cam;1537 Reino do Cam;1549 Reino do Cam
Penang 100.33 5.41|1525 Kedah;1537 Kedah;1549 Kedah
Banyuwangi 114.37 -8.22|1525 Reino de Bla;1537 Reino de Bla;1549 Reino de Bla
Jolo 121.0 6.05|1525 Sultanato de Sulu;1537 Sultanato de Sulu;1549 Sultanato de Sulu
Naha 127.68 26.21|1525 Reino de Ry/Reino das Ry/Ryukyu;1537 Reino de Ry/Reino das Ry/Ryukyu;1549 Reino de Ry/Reino das Ry/Ryukyu
El_Jadida -8.5 33.25|1525 Mazagão;1537 Mazagão;1549 Mazagão
Murzuq 13.92 25.92|1525 Fezzan;1537 Fezzan;1549 Fezzan
Sennar 33.57 13.55|1525 Sultanato Funje;1537 Sultanato Funje;1549 Sultanato Funje
El_Obeid 30.22 13.18|1525 Sultanato Fun;1537 Sultanato Fun;1549 Sultanato Fun
Kilwa 39.51 -8.96|1525 Sultanato de Kil;1537 Sultanato de Kil;1549 Sultanato de Kil
Oió 3.93 7.85|1525 Império de Oió;1537 Império de Oió;1549 Império de Oió
Kano 8.52 12.0|1525 Estados hau;1537 Estados hau;1549 Estados hau
Graaff-Reinet 24.53 -32.25|1525 Povos/Khoi/San;1537 Povos/Khoi/San;1549 Povos/Khoi/San
Chattanooga -85.31 35.05|1525 Reserva/Nação Che;1537 Reserva/Nação Che;1549 Reserva/Nação Che
San_Francisco -122.42 37.77|1525 */-;1537 */-;1549 */-
San_Diego -117.16 32.72|1525 */-;1537 */-;1549 */-
Kingston -76.79 17.97|1525 Jamaica/Índias Ocid;1537 Jamaica/Índias Ocid;1549 Jamaica/Índias Ocid
Santo_Domingo -69.9 18.48|1525 Santo Domingo (E;1537 Santo Domingo (E;1549 Santo Domingo (E
Sydney 151.21 -33.87|1525 Povos;1537 Povos;1549 Povos
Alice_Springs 133.88 -23.7|1525 Arrernte;1537 Arrernte;1549 Arrernte
Auckland 174.76 -36.85|1525 Nova Zel;1537 Nova Zel;1549 Nova Zel
Honolulu -157.86 21.31|1525 Reino/Reinos/Ilhas Hav;1537 Reino/Reinos/Ilhas Hav;1549 Reino/Reinos/Ilhas Hav
Papeete -149.57 -17.54|1525 Taiti/Reino/Povos;1537 Taiti/Reino/Povos;1549 Taiti/Reino/Povos'''
if __name__=='__main__':
    n=ok=0
    for l in T.split('\n'):
        c,r=l.split('|'); c,lo,la=c.rsplit(None,2)
        for t in re.split(r';(?! )',r):
            y,e=t.split(' ',1); q=quem(float(lo),float(la),int(y)); n+=1; b=any(q in('-','*None') if x in('*','-') else q.lstrip('*').startswith(x) for x in e.split('/')); ok+=b
            if not b: print('DIFERE',c,y,'esperado',e,'| veio',q)
    print(ok,'de',n)
