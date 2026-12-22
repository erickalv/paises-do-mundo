"""Prova do bloco: em cidades de resposta conhecida, quem governa em 31/dez nas formas gravadas (None = o país do mapa).
python3 cidades.py b21-formas.json"""
import json,sys
from shapely.geometry import Polygon,Point
S=json.load(open(sys.argv[1]))
def quem(lo,la,y):
    r=None
    for s in S:
        if s['y0']<=y<=s['y1'] and any(Polygon(p[0],p[1:]).buffer(0).contains(Point(lo*100,la*100)) for p in s['p']): r=s['e']
    return r
T='''Raqqa 39.01 35.95 2015 b-ei 2018 b-rojava 2026 -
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
