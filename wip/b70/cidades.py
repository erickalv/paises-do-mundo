"""Prova do bloco: em cidades de resposta conhecida, quem governa em 31/dez nas formas gravadas (None = o país do mapa; até 1,5 km da costa ainda conta).
python3 cidades.py b21-formas.json"""
import json,sys
from shapely.geometry import Polygon,Point
S=json.load(open(sys.argv[1] if len(sys.argv)>1 else "b23-formas.json"))
def quem(lo,la,y):
    r=None
    for s in S:
        if s['y0']<=y<=s['y1'] and any(Polygon(p[0],p[1:]).buffer(0).distance(Point(lo*100,la*100))<1.5 for p in s['p']): r=s['e']
    return r
T='''Hamburgo 10.0 53.55 1946 b-alemanha-uk 1948 b-alemanha-uk 1949 -
Munique 11.58 48.14 1946 b-alemanha-eua
Bremen 8.8 53.08 1947 b-alemanha-eua
Frankfurt 8.68 50.11 1946 b-alemanha-eua
Colônia 6.96 50.94 1948 b-alemanha-uk
Mainz 8.2 49.98 1947 b-alemanha-fr
Friburgo 7.85 47.99 1948 b-alemanha-fr
Dresden 13.74 51.05 1948 b-alemanha-urss 1949 -
Leipzig 12.37 51.34 1946 b-alemanha-urss
Berlim-Oriental-Lichtenberg 13.48 52.52 1946 b-berlim-aliada 1948 b-alemanha-urss 1949 -
Berlim-Tempelhof 13.38 52.47 1947 b-berlim-aliada 1948 b-berlim-ocidental 1961 b-berlim-ocidental 1974 b-berlim-ocidental
Sarrebruck 7.0 49.23 1946 b-alemanha-fr 1947 b-sarre 1956 b-sarre 1957 -
Viena 16.37 48.21 1946 b-viena 1954 b-viena 1955 -
Salzburgo 13.05 47.8 1950 b-austria-eua
Gallneukirchen 14.41 48.36 1950 b-austria-urss
Graz 15.44 47.07 1950 b-austria-uk
Innsbruck 11.39 47.27 1954 b-austria-fr 1955 -
Trieste 13.77 45.65 1946 b-marca-juliana 1947 b-trieste-a 1953 b-trieste-a 1954 -
Gorizia 13.62 45.94 1946 b-marca-juliana 1947 -
Koper 13.73 45.54 1947 b-trieste-b 1953 b-trieste-b 1954 -
Pula 13.85 44.87 1946 b-marca-juliana 1947 -
Rodes 28.22 36.44 1946 b-dodecaneso 1947 -
Kirkkonummi-Porkkala 24.42 60.0 1950 b-porkkala 1955 b-porkkala 1956 -
Sokal 24.28 50.48 1950 b-sokal 1951 -
Ustrzyki 22.59 49.43 1950 b-ustrzyki 1951 -
Elten 6.17 51.86 1948 b-alemanha-uk 1955 b-elten 1963 -
Kyrenia 33.32 35.33 1973 - 1974 b-chipre-norte
Umm-al-Fahm 35.15 32.52 1948 b-triangulo 1949 -
Eilat 34.95 29.56 1948 b-neguev-sul 1949 -
El-Arish 33.8 31.12 1955 - 1956 b-sinai-1956 1957 -
Gaza 34.46 31.5 1956 b-sinai-1956 1957 -
Suez 32.53 29.97 1973 -
Fayid 32.31 30.32 1973 b-canal-oeste 1974 -
Qantara-Leste 32.33 30.85 1972 - 1973 b-sinai-egito 1974 b-sinai-egito
Quneitra 35.845 33.125 1966 - 1967 b-gola 1973 b-gola 1974 -
Nizwa 57.53 22.93 1950 b-ima-oma 1954 b-ima-oma 1955 -
Ibri 56.52 23.23 1950 b-ima-oma 1954 -
Mascate 58.4 23.6 1950 -
Rakhyut 53.42 16.75 1970 b-dhofar 1974 b-dhofar 1975 -
Salalah 54.09 17.02 1970 -
Saná 44.21 15.35 1965 -
Sadah 43.76 16.94 1965 -
Al-Hazm 44.78 16.16 1962 b-iemen-ima 1968 b-iemen-ima 1969 -
Galala 44.82 36.62 1965 b-curdistao-pdk 1974 b-curdistao-pdk 1975 -
Gwadar 62.33 25.12 1957 b-gwadar 1958 -
Tetuão -5.37 35.57 1955 b-marrocos-espanhol 1956 -
Melilla-Nador -2.93 35.17 1950 b-marrocos-espanhol
Tânger -5.8 35.77 1950 b-tanger 1956 -
Tarfaya -12.93 27.94 1957 b-cabo-juby 1958 -
Sidi-Ifni -10.17 29.38 1956 b-ifni 1968 b-ifni 1969 -
Ho 0.47 6.61 1955 b-togo-britanico 1956 -
Buea 9.24 4.15 1960 b-camaroes-britanicos 1961 -
Maiduguri 13.15 11.83 1955 -
Uagadugu -1.52 12.37 1946 -
Fada 0.36 12.06 1946 b-volta-niger 1947 -
Jijiga 42.8 9.35 1947 b-ogaden-britanico 1950 -
Degehabur 43.55 8.22 1947 b-ogaden-britanico
Halaib 36.65 22.22 1955 - 1960 b-halaib 1993 b-halaib 1994 -
Enugu 7.5 6.45 1966 - 1967 -
Umuahia 7.49 5.53 1967 b-biafra 1968 b-biafra 1969 -
Owerri 7.03 5.48 1967 b-biafra 1968 - 1969 b-biafra
Lubumbashi 27.48 -11.66 1960 b-catanga 1962 - 1963 -
Kolwezi 25.47 -10.72 1961 b-catanga 1962 b-catanga
Kisangani 25.19 .52 1960 b-stanleyville 1961 - 1964 -
Yining 81.32 43.91 1946 b-tres-distritos 1948 b-tres-distritos 1949 -
Urumqi 87.6 43.8 1947 -
Dalian 121.6 38.92 1949 b-porto-artur 1951 -
Lüshun 121.26 38.81 1954 b-porto-artur 1955 -
Harbin 126.64 45.75 1946 b-china-pcc 1948 b-china-pcc 1949 -
Shenyang 123.43 41.8 1947 - 1948 b-china-pcc
Changchun 125.32 43.88 1947 - 1948 b-china-pcc
Pequim 116.4 39.9 1948 -
Jinan 117.0 36.67 1947 - 1948 b-china-pcc
Nanquim 118.78 32.06 1948 -
Haikou 110.33 20.03 1949 b-roc-ilhas 1950 -
Kaesong 126.55 37.97 1948 b-coreia-sul-38 1950 -
Sokcho 128.59 38.2 1948 b-coreia-norte-38 1951 -
Naze 129.49 28.37 1950 b-amami 1953 -
Hyderabad 78.47 17.37 1947 b-hyderabad 1948 -
Quetta 67.0 30.2 1947 -
Pondicherry 79.83 11.93 1953 b-india-francesa 1954 -
Chandernagor 88.37 22.87 1949 b-india-francesa 1950 -
Silvassa 73.0 20.27 1950 b-damao-diu 1955 b-dadra 1961 -
Damão 72.85 20.41 1960 b-damao-diu 1961 -
Mong-Hsat 99.25 20.53 1951 b-kmt 1954 -
Hanói 105.84 21.03 1946 - 1953 -
Vinh 105.69 18.67 1950 b-viet-minh 1953 b-viet-minh 1954 -
Lang-Son 106.76 21.85 1948 - 1950 b-viet-minh
Saigon 106.67 10.78 1974 -
Loc-Ninh 106.59 11.843 1971 - 1972 b-grp-vietna 1974 b-grp-vietna 1975 -
Dong-Ha 107.1 16.82 1971 - 1973 b-grp-vietna
Sam-Neua 104.05 20.41 1955 b-pathet-lao 1958 - 1965 b-pathet-lao
Vientiane 102.6 17.97 1970 -
Kratié 106.02 12.49 1969 - 1970 b-khmer-vermelho 1974 b-khmer-vermelho 1975 -
Phnom-Penh 104.92 11.56 1974 -
Yogyakarta 110.37 -7.8 1946 b-indonesia-republica 1947 b-indonesia-republica 1948 -
Jacarta 106.83 -6.18 1946 -
Banda-Aceh 95.32 5.55 1948 b-indonesia-republica 1949 -
The-Valley -63.05 18.22 1967 b-anguila 1969 -
Sierra-Maestra -76.89 19.98 1957 - 1958 b-cuba-rebelde 1959 -
Havana -82.37 23.13 1958 -
Sucumi 41.02 43.0 1992 - 1993 b-abkhazia
Gudauta 40.63 43.1 1991 - 1992 b-abkhazia
Tiraspol 29.6 46.84 1991 - 1992 b-transnistria
Comrat 28.65 46.3 1990 - 1993 b-gagauzia 1995 -
Knin 16.2 44.04 1990 - 1991 b-krajina 1994 b-krajina 1995 -
Vukovar 19.0 45.35 1991 b-krajina 1995 b-krajina 1996 b-eslavonia-onu 1998 -
Okučani 17.2 45.26 1994 b-krajina 1995 -
Zadar 15.23 44.12 1993 -
Osijek 18.69 45.55 1992 -
Banja-Luka 17.19 44.77 1992 b-srpska 1995 -
Pale 18.57 43.82 1994 b-srpska
Tuzla 18.67 44.54 1993 -
Srebrenica 19.3 44.1 1994 -
Drvar 16.38 44.37 1994 b-srpska 1995 -
Goražde 18.98 43.67 1993 -
Bihać 15.87 44.81 1993 -
Mostar-oeste 17.78 43.34 1993 b-herceg-bosna 1994 -
Berlim-Ocidental 13.33 52.5 1975 b-berlim-ocidental 1989 b-berlim-ocidental 1990 -
Berlim-Oriental 13.45 52.52 1980 -
Grozny 45.69 43.31 1990 - 1992 b-chechenia 1994 b-chechenia 1995 - 1997 b-chechenia 1999 -
Shusha 46.75 39.76 1991 - 1992 b-artsaque
Kalbajar 46.04 40.1 1992 - 1993 b-artsaque
Kyrenia 33.32 35.33 1975 b-chipre-norte
Quneitra-Golã 35.75 33.0 1975 b-gola
El-Arish 33.8 31.12 1978 - 1979 b-sinai-egito
Santa-Catarina 33.95 28.56 1978 - 1979 b-sinai-egito 1981 b-sinai-egito
Sharm 34.32 27.9 1980 -
Sidon 35.37 33.56 1981 - 1982 b-libano-israel 1984 b-libano-israel 1985 -
Marjayoun 35.59 33.36 1980 b-libano-livre 1990 b-libano-israel
Beirute 35.5 33.89 1982 -
Khorramshahr 48.18 30.45 1979 - 1980 b-ira-iraque 1981 b-ira-iraque 1982 -
Abadan 48.3 30.34 1981 -
Bostan 48.0 31.72 1980 b-ira-iraque 1981 -
al-Faw 48.47 29.98 1985 - 1986 b-faw 1988 -
Erbil 44.01 36.19 1990 - 1991 b-curdistao-iraque
Smara -11.67 26.74 1980 b-saara-marrocos
Dakhla -15.93 23.7 1977 b-saara-mauritania 1979 b-saara-marrocos
Mahbes -9.0 27.45 1982 b-saara-polisario 1985 b-saara-marrocos
Aousserd -14.33 22.55 1986 b-saara-polisario 1987 b-saara-marrocos
Aouzou 17.43 21.82 1980 b-aouzou 1994 -
Faya 19.1 17.93 1982 - 1984 b-chade-norte 1987 -
Asmara 38.93 15.33 1977 - 1990 - 1991 b-eritreia-fple 1993 -
Keren 38.45 15.78 1977 b-eritreia-fple 1979 -
Nakfa 38.48 16.67 1980 b-eritreia-fple
Massawa 39.45 15.61 1989 - 1990 b-eritreia-fple
Mekele 39.47 13.5 1988 - 1989 b-tigre-fplt 1991 -
Jijiga 42.8 9.35 1976 - 1977 b-ogaden 1978 -
Harar 42.13 9.31 1977 -
Hargeisa 44.06 9.56 1990 - 1991 b-somalilandia
Huambo 15.74 -12.77 1975 b-unita 1976 - 1993 b-unita 1994 -
Jamba 22.6 -17.45 1985 b-unita 1998 b-unita 1999 -
Luanda 13.24 -8.83 1975 - 1993 -
Kuito 16.93 -12.38 1993 -
Gbarnga -9.47 6.99 1991 b-npfl 1995 b-npfl 1997 -
Monróvia -10.8 6.31 1991 - 1992 -
Tubmanburg -10.82 6.87 1993 b-ulimo
Makeni -12.04 8.88 1997 - 1998 b-ruf 1999 b-ruf
Freetown -13.23 8.48 1998 -
Goma 29.22 -1.67 1995 - 1996 b-afdl 1997 - 1998 b-rcd-goma
Kisangani 25.19 .52 1997 - 1998 b-rcd-goma
Gbadolite 21.0 4.28 1998 - 1999 b-mlc
Torit 32.57 4.41 1988 - 1989 b-spla 1992 -
Yei 30.68 4.09 1996 - 1997 b-spla 2004 b-spla 2005 -
Juba 31.6 4.85 1991 - 2000 -
Mthatha 28.78 -31.59 1975 - 1976 b-transkei 1994 -
Mmabatho 25.63 -25.85 1977 b-bop
Thohoyandou 30.48 -22.95 1978 - 1979 b-venda
Bisho 27.44 -32.85 1980 - 1981 b-ciskei
Walvis-Bay 14.51 -22.95 1976 - 1980 b-walvis 1994 -
Pangkham 99.13 22.17 1980 b-pcb 1990 b-wa
Laukkai 98.76 23.69 1980 b-pcb 1990 b-kokang 2010 -
Mong-La 100.03 21.67 1980 b-pcb 1990 b-mong-la 2020 b-mong-la
Jaffna 80.01 9.66 1989 - 1991 b-tamil 1995 -
Kilinochchi 80.4 9.39 1995 b-tamil 1996 - 1998 b-tamil
Kandahar 65.71 31.61 1993 - 1994 b-taliba 1996 -
Herat 62.2 34.35 1994 - 1995 b-taliba
Cabul 69.17 34.53 1995 - 1997 -
Mazar 67.11 36.7 1997 b-alianca-norte 1998 -
Faizabad 70.58 37.12 1998 b-alianca-norte
Arawa 155.55 -6.22 1989 - 1990 b-bougainville 1991 -
Pristina 21.17 42.66 1998 - 1999 b-kosovo-onu
Mutsamudu 44.4 -12.17 1996 - 1997 b-anjouan
Raqqa 39.01 35.95 2015 b-ei 2018 b-rojava 2026 -
Mossul 43.13 36.34 2014 b-ei 2017 -
Alepo 37.16 36.2 2025 -
Damasco 36.29 33.51 2015 -
Saná 44.21 15.35 2015 b-houthis 2026 b-houthis
Áden 45.0 12.86 2019 b-sts 2020 b-sts 2026 -
Bengasi 20.07 32.12 2020 b-libia-leste
Trípoli 13.19 32.89 2020 -
El-Fasher 25.35 13.63 2024 - 2025 b-rsf
Cartum 32.53 15.55 2023 b-rsf 2025 -
Goma 29.22 -1.67 2001 b-rcd-goma 2012 - 2024 - 2025 b-m23
Kisangani 25.19 .52 2001 b-rcd-goma 2003 -
Gbadolite 21.0 4.28 2001 b-mlc
Mariupol 37.54 47.1 2021 - 2022 b-ucrania-ocupada
Kherson 32.62 46.64 2022 -
Donetsk 37.8 48.0 2015 b-donetsk 2022 b-ucrania-ocupada
Stepanakert 46.75 39.82 2022 b-artsaque 2023 -
Shusha 46.75 39.76 2019 b-artsaque 2020 -
Hargeisa 44.06 9.56 2010 b-somalilandia
Las-Anod 47.36 8.48 2015 b-somalilandia 2023 -
Kilinochchi 80.4 9.39 2005 b-tamil 2009 -
Jaffna 80.01 9.66 2005 -
Bouaké -5.03 7.69 2003 b-costa-marfim-norte 2007 -
Abidjan -4.02 5.33 2003 -
Kidal 1.41 18.44 2015 b-kidal 2024 -
Timbuktu -3.0 16.77 2012 b-mali-norte 2013 -
Lashio 97.75 22.94 2024 b-kokang 2025 -
Mrauk-U 93.19 20.59 2025 b-arakan
Mekele 39.47 13.5 2020 - 2021 b-tigre 2022 -
Faizabad 70.58 37.12 2000 b-alianca-norte
Mazar 67.11 36.7 2000 -
Erbil 44.01 36.19 2001 b-curdistao-iraque 2003 -
Kirkuk 44.39 35.47 2001 -
Bosaso 49.18 11.28 2015 -
Pristina 21.17 42.66 2005 b-kosovo-onu 2008 -
Rafah 34.25 31.29 2025 b-gaza-israel
Gaza 34.46 31.5 2006 - 2025 b-gaza
Laayoune -13.2 27.15 2010 b-saara-marrocos
Tifariti -10.57 26.16 2010 -
Sucumi 41.02 43.0 2005 b-abkhazia
Tsjinvali 43.97 42.23 2005 b-ossetia'''
n=ok=0
for l in T.split('\n'):
    c,lo,la,*r=l.split()
    for y,e in zip(r[::2],r[1::2]):
        q=quem(float(lo),float(la),int(y)) or '-'; n+=1; ok+=q==e
        if q!=e: print('DIFERE',c,y,'esperado',e,'veio',q)
print(ok,'de',n)
