import re
t=open('../b67/zonas67.py').read()
def r(a,b,c=1):
    global t
    assert t.count(a)>=1,a; t=t.replace(a,b) if c==0 else t.replace(a,b,c)
def lista(ini,novo,todas=False):
    """troca a lista [...] que vem logo depois de `ini`"""
    global t
    i=0; n=0
    while True:
        i=t.find(ini+'[',i)
        if i<0: break
        j=t.index(']',i); t=t[:i]+ini+novo+t[j+1:]; i+=len(ini)+len(novo); n+=1
        if not todas: break
    assert n,ini
r('1125-1149 (linha solta)','1100-1124 (linha solta)'); r('pontos67.txt','pontos68.txt',0); r('<=1149<=','<=1124<='); r('D[1149]','D[1124]'); r('nomes67.py','nomes68.py',0)
# França e Gales
lista("'fl':","[('1100-1110','Condado de Flandres (Roberto II)'),('1111-1118','Condado de Flandres (Balduíno VII)'),('1119-1124','Condado de Flandres (Carlos, o Bom)')]")
lista("'nb_':","'Normandia (Henrique I da Inglaterra)','rb_':'Normandia (Roberto Curthose)','me_':'Condado do Maine (Elias de La Flèche)'")
lista("'aq_':","'Ducado da Aquitânia (Guilherme IX)'"); lista("'aj_':","[('1100-1108','Condado de Anjou (Fulco IV)'),('1109-1124','Condado de Anjou (Fulco V)')]"); lista("'e':","[('1100-1124','Condado de Anjou (Fulco V)')]")
lista("'go_':","'Gwynedd (Gruffudd ap Cynan)'"); lista("'pm_':","[('1100-1115','Powys (filhos de Bleddyn ap Cynfyn)'),('1116-1124','Powys (Maredudd ap Bleddyn)')]"); lista("'dh_':","'Deheubarth (Gruffydd ap Rhys)'")
# Polônia e Rus
r("BO3='Polônia (Boleslau III, o Boca-Torta)'","BO3=[('1100-1101','Polônia (Ladislau I Herman)'),('1102-1124','Polônia (Boleslau III, o Boca-Torta)')]")
lista("BO4=","[('1100-1124','Polônia (Boleslau III, o Boca-Torta)')]"); lista("GPN=","[('1100-1101','Polônia (Ladislau I Herman)'),('1102-1106','Grande Polônia e Mazóvia (Zbigniew)'),('1107-1124','Polônia (Boleslau III, o Boca-Torta)')]")
r("LES_={'b3':BO3,","LES_={'b3':BO3,'zb_':'Grande Polônia e Mazóvia (Zbigniew)','mo_':'Terras de Vladimir Monômaco (Pereiaslavl, Smolensk, Rostov e Novgorod)',")
lista("'ha_':","'Peremyshl e Terebovl (Rostislavichi)'"); lista("'kv':","[('1100-1112','Rus de Kiev (Sviatopolk II)'),('1113-1124','Rus de Kiev (Vladimir Monômaco)')]")
# Hungria e Bálcãs
lista("DCL=","[('1100','Dóclea (Constantino Bodin)'),('1101-1124','Dóclea (sucessores de Bodin)')]"); r("'bs_':'Bósnia (senhores locais)',","'bs_':'Bósnia (senhores locais)','dl_':'Cidades da Dalmácia (bizantinas de nome)',")
# Oriente: o Império Seljúcida de Barkiyaruq e de Muhammad I até abril de 1118; depois Mahmud II no Iraque e Sanjar no leste
r("SJI='Sultanato Seljúcida do Iraque'","SJI=[('1100-1104','Império Seljúcida (Barkiyaruq)'),('1105-1117','Império Seljúcida (Muhammad I)'),('1118-1124','Sultanato Seljúcida do Iraque')]")
r("SAN='Grande Império Seljúcida (Sanjar)'","SAN=[('1100-1117','Khorasan (Sanjar, malique seljúcida)'),('1118-1124','Grande Império Seljúcida (Sanjar)')]")
lista("MOS=","[('1100-1101','Mosul (Kerbogha)'),('1102-1105','Mosul (Jikirmish)'),('1106-1107','Mosul (Jawali)'),('1108-1112','Mosul (Mawdud)'),('1113-1124','Mosul (governadores seljúcidas)')]"); lista("ZHA=","[('1100-1124','Império Zênguida (Imad al-Din Zengi)')]")
lista("KWA=","'Corásmia (Qutb al-Din Muhammad)'"); lista("GHU=","'Reino Ghúrida (Izz al-Din Husayn)'"); lista("'er_':","MOS")
lista("'kk':","'Canato Caracânida (vassalo seljúcida)'"); lista("'ca_':","'Carlucos'")
r("'ge':GEO_,'sh':TIM","'ge':GEO_,'ht_':'Reino da Caquétia e Herécia','td_':'Reino de Tashir-Dzoraget','sh':TIM")
i=t.index("cada('anat'"); j=t.index('\n',i); cab,a,fim=t[:i],t[i:j],t[j:]; t=a
lista("'dm_':","[('1100-1103','Emirado Danismêndida (Danismende Gazi)'),('1104-1124','Emirado Danismêndida (Emir Ghazi)')]")
lista("'ed_':","[('1100-1117','Condado de Edessa (Balduíno II)'),('1118','Condado de Edessa (Balduíno II)'),('1119-1124','Condado de Edessa (Joscelino I)')],'gm_':'Melitene (Gabriel)','kg_':'Kaysun e Raban (Kogh Vasil)','cb_':'Harput (Çubuk e Mehmed)','sj':SJI")
lista("'mk_':","'Mengujekidas'"); lista("'cl':","[('1100-1101','Armênios da Cilícia (Constantino I)'),('1102-1124','Armênios da Cilícia (Toros I)')]"); a=t; t=cab+a+fim
# Índia e Ceilão
r("vr_='Vanga (dinastia Varman)'","vr_='Vanga (dinastia Varman)',sv_='Utkala (Somavamshis)',ch_='Reino Chera de Mahodayapuram'")
r("cm_='Reino Chahamana de Ajmer'","cm_=[('1100-1112','Reino Chahamana de Sakambhari'),('1113-1124','Reino Chahamana de Ajmer')]")
lista("'pn_':","[('1100-1110','Reino de Polonnaruwa (Vijayabahu I)'),('1111-1124','Reino de Polonnaruwa (Vikramabahu I)')]"); lista("'dk_':","'Dakkhinadesa (príncipes locais)'")
# Magrebe
lista("AVR=","[('1100-1105','Império Almorávida (Yusuf ibn Tashfin)'),('1106-1124','Império Almorávida (Ali ibn Yusuf)')]"); lista("ALH=","'Almóadas (Ibn Tumart)'"); lista("'si':","'Condado da Sicília (Rogério II)'")
if "zg=[" in t: lista("zg=","'Reino da Etiópia (fim da dinastia axumita)'")
if "'zg':[" in t: lista("'zg':","'Reino da Etiópia (fim da dinastia axumita)'")
open('zonas68.py','w').write(t)
print('ainda com anos de 1125-1149:',[(n+1,l[:110],re.findall(r"'11(?:2[5-9]|[34]\d)[^']*','[^']*'",l)[:4]) for n,l in enumerate(t.split('\n')) if re.search(r"'11(2[5-9]|[34]\d)",l)])
