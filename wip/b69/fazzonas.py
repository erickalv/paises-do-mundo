import re
t=open('../b68/zonas68.py').read()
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
r('1100-1124 (linha solta)','1075-1099 (linha solta)'); r('pontos68.txt','pontos69.txt',0); r('<=1124<=','<=1099<='); r('D[1124]','D[1099]'); r('nomes68.py','nomes69.py',0)
# França e Gales
lista("'fl':","[('1075-1092','Condado de Flandres (Roberto I, o Frísio)'),('1093-1099','Condado de Flandres (Roberto II)')]")
r("'nb_':'Normandia (Henrique I da Inglaterra)'","'nb_':[('1075-1086','Normandia (Guilherme I da Inglaterra)'),('1087-1099','Normandia (Guilherme II da Inglaterra)')]")
r("'me_':'Condado do Maine (Elias de La Flèche)'","'me_':[('1075-1092','Condado do Maine (Hugo V)'),('1093-1099','Condado do Maine (Elias de La Flèche)')]")
r("'aq_':'Ducado da Aquitânia (Guilherme IX)'","'aq_':[('1075-1085','Ducado da Aquitânia (Guilherme VIII)'),('1086-1099','Ducado da Aquitânia (Guilherme IX)')]"); lista("'aj_':","'Condado de Anjou (Fulco IV)'"); lista("'e':","'Condado de Anjou (Fulco IV)'")
r("'go_':'Gwynedd (Gruffudd ap Cynan)'","'go_':[('1075-1080','Gwynedd (Trahaearn ap Caradog)'),('1081-1099','Gwynedd (Gruffudd ap Cynan)')],'mg_':'Morgannwg e Gwent (reis galeses)','br_':'Brycheiniog'")
lista("'pm_':","'Powys (filhos de Bleddyn ap Cynfyn)'"); r("'dh_':'Deheubarth (Gruffydd ap Rhys)'","'dh_':[('1075-1077','Deheubarth (Rhys ab Owain)'),('1078-1099','Deheubarth (Rhys ap Tewdwr)')]")
# Polônia e Rus
PL="[('1075-1078','Polônia (Boleslau II, o Generoso)'),('1079-1099','Polônia (Ladislau I Herman)')]"
lista("BO3=",PL); lista("BO4=",PL); lista("GPN=",PL)
lista("'kv':","[('1075-1076','Rus de Kiev (Sviatoslav II)'),('1077','Rus de Kiev (Iziaslav I)'),('1078-1092','Rus de Kiev (Vsevolod I)'),('1093-1099','Rus de Kiev (Sviatopolk II)')],'vv_':'Terras de Vsevolod (Pereiaslavl, Smolensk e Rostov)'")
r("'vo_':'Principado da Volínia'","'vo_':'Volínia (Davi Igorevich)'")
# Hungria e Bálcãs
lista("DCL=","[('1075-1080','Dóclea (Mihailo)'),('1081-1099','Dóclea (Constantino Bodin)')]"); r("'dl_':'Cidades da Dalmácia (bizantinas de nome)'","'dl_':'Cidades da Dalmácia (bizantinas de nome)','cr_':[('1075-1088','Reino da Croácia (Zvonimir)'),('1089-1090','Reino da Croácia (Estêvão II)'),('1091-1096','Reino da Croácia (Petar Snačić e outros)')]")
r("'arb':'Principado de Arbanon'","'arb':'Principado de Arbanon','ap_':'Ducado da Apúlia (Roberto Guiscardo)'")
# Oriente
lista("SJI=","[('1075-1091','Império Seljúcida (Malik Shah I)'),('1092-1099','Império Seljúcida (Barkiyaruq)')]")
lista("SAN=","[('1075-1091','Império Seljúcida (Malik Shah I)'),('1092-1096','Khorasan (Arslan Arghun)'),('1097-1099','Khorasan (Sanjar, malique seljúcida)')]")
lista("MOS=","[('1075-1095','Mosul (uqáilidas)'),('1096-1099','Mosul (Kerbogha)')]"); r("KWA='Corásmia (Qutb al-Din Muhammad)'","KWA=[('1075-1091','Império Seljúcida (Malik Shah I)'),('1092-1096','Império Seljúcida (Barkiyaruq)'),('1097-1099','Corásmia (Qutb al-Din Muhammad)')]")
r("GHU='Reino Ghúrida (Izz al-Din Husayn)'","GHU='Reino Ghúrida (chefes locais)'"); r("'kk':'Canato Caracânida (vassalo seljúcida)'","'kk':[('1075-1088','Canato Caracânida Ocidental'),('1089-1099','Canato Caracânida (vassalo seljúcida)')]")
i=t.index("cada('basra'"); t=t[:i]+t[i:].replace("{'sj':SJI,","{'sj':SJI,'uq_':'Mosul (uqáilidas)',",1)
i=t.index("cada('anat'"); j=t.index('\n',i); cab,a,fim=t[:i],t[i:j],t[j:]; t=a
lista("'dm_':","'Emirado Danismêndida (Danismende Gazi)'"); lista("'ed_':","'Condado de Edessa (Balduíno I)'"); lista("'cl':","[('1075-1094','Armênios da Cilícia (Ruben I)'),('1095-1099','Armênios da Cilícia (Constantino I)')]")
r("{'dv_':","{'ck_':'Esmirna e Éfeso (Çaka e outros emires)','tk_':'Turcomanos da Anatólia','fl_':'Terras de Filareto Bracâmio','mw_':'Emirado Maruânida','th_':'Edessa (Thoros)','dv_':"); a=t; t=cab+a+fim
# Índia, Magrebe e Iêmen
r("sv_='Utkala (Somavamshis)'","sv_='Utkala (Somavamshis)',kv_='Varendra (chefes caivartas)',kn_='Kannauj (raxtracutas)'")
r("cm_=[('1100-1112','Reino Chahamana de Sakambhari'),('1113-1124','Reino Chahamana de Ajmer')]","cm_='Reino Chahamana de Sakambhari'"); lista("'pn_':","'Reino de Polonnaruwa (Vijayabahu I)'")
lista("AVR=","'Império Almorávida (Yusuf ibn Tashfin)'"); r("'si':'Condado da Sicília (Rogério II)'","'si':'Condado da Sicília (Rogério I)','sf_':'Sfax (Hammu ibn Malil)','mz_':'Tlemcen (magrauas)','ce_':'Ceuta e Tânger (Suqut al-Barghawati e o filho)'")
r("'sy_':'Reino Sulayhida (rainha Arwa)'","'sy_':[('1075-1085','Reino Sulayhida (al-Mukarram Ahmad)'),('1086-1099','Reino Sulayhida (rainha Arwa)')]")
i=t.index("cada('mar',"); t=t[:i]+t[i:].replace("{'av_':AVR","{**MGR,'av_':AVR",1)
open('zonas69.py','w').write(t)
print('ainda com anos de 1100-1124:',[(n+1,l[:110],re.findall(r"'11(?:[01]\d|2[0-4])[^']*','[^']*'",l)[:4]) for n,l in enumerate(t.split('\n')) if re.search(r"'11([01]\d|2[0-4])",l)])
