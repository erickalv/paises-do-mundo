import re
t=open('../b66/zonas66.py').read()
def r(a,b,c=1):
    global t
    assert t.count(a)>=1,a; t=t.replace(a,b) if c==0 else t.replace(a,b,c)
def bl(ini,fim,novo):
    """troca o primeiro trecho de `ini` até `fim` (sem ele)"""
    global t
    i=t.index(ini); j=t.index(fim,i); t=t[:i]+novo+t[j:]
r('1150-1174 (linha solta)','1125-1149 (linha solta)'); r('pontos66.txt','pontos67.txt',0); r('<=1174<=','<=1149<='); r('D[1174]','D[1149]'); r('nomes66.py','nomes67.py',0)
# França e Gales
bl("'fl':[('1150-1167'","]}","'fl':[('1125-1126','Condado de Flandres (Carlos, o Bom)'),('1127','Condado de Flandres (Guilherme Clito)'),('1128-1149','Condado de Flandres (Teodorico da Alsácia)')],'nb_':[('1125-1134','Normandia (Henrique I da Inglaterra)'),('1135-1144','Normandia (Estêvão da Inglaterra)')],'aq_':[('1125-1126','Ducado da Aquitânia (Guilherme IX)'),('1127-1136','Ducado da Aquitânia (Guilherme X)')],'aj_':[('1125-1128','Condado de Anjou (Fulco V)'),('1129-1143','Condado de Anjou (Geoffrey Plantageneta)'),('1144-1149','Normandia e Anjou (casa de Anjou)')],'e':[('1125-1149','Condado de Anjou (Fulco V)')")
r("'aj':AJO,'pt'","'pt'")
bl("{'go_':'Gwynedd","},P=","{'go_':[('1125-1136','Gwynedd (Gruffudd ap Cynan)'),('1137-1149','Gwynedd (Owain Gwynedd)')],'pm_':[('1125-1131','Powys (Maredudd ap Bleddyn)'),('1132-1149','Powys (Madog ap Maredudd)')],'dh_':[('1125-1136','Deheubarth (Gruffydd ap Rhys)'),('1137-1149','Deheubarth (filhos de Gruffydd ap Rhys)')]")
# Rus e Polônia
bl("BO4='Polônia","DKN='Galícia (Dmytro Dedko)'","BO3='Polônia (Boleslau III, o Boca-Torta)'; LD2='Polônia (Ladislau II, o Exilado)'; BO4=[('1138-1145','Mazóvia e Cujávia (Boleslau IV)'),('1146-1149','Polônia (Boleslau IV, o Crespo)')]; KRN=BO3; MZN=BO3\nGPN=[('1138-1149','Grande Polônia (Mieszko, o Velho)')]; SDN='Sandomierz (Henrique)'; ")
r("LES_={'b4':BO4,","LES_={'b3':BO3,'ld_':LD2,'b4':BO4,")
bl("'ha_':[(",",'vo_'","'ha_':[('1125-1140','Peremyshl e Terebovl (Rostislavichi)'),('1141-1149','Galícia (Volodymyrko)')]")
bl("'vo_':[(",",'pmr'","'vo_':'Principado da Volínia'"); bl("'pmr':[(",",'pr'","'pmr':'Pomerélia (duques locais)'")
r("'kv':'Principado de Kiev'","'kv':[('1125-1131','Rus de Kiev (Mstislau, o Grande)'),('1132-1149','Principado de Kiev')]")
# Hungria e Bálcãs
r("'bo':'Banato da Bósnia (Borić)'","'bs_':'Bósnia (senhores locais)'"); r("SRK='Reino da Sérvia'","SRK=[('1125-1144','Sérvia (Uroš I)'),('1145-1149','Sérvia (Uroš II)')]") if 0 else None
bl("'du_':'Principado da Dóclea",",","'du_':DCL"); bl("'du_':'Principado da Dóclea",",","'du_':DCL")
r("SUL_=IO;","DCL=[('1125-1145','Dóclea (Gradihna e outros)'),('1146-1149','Principado da Dóclea (Radoslau)')]; SUL_=IO;")
r("Reino da Sicília (Guilherme I)","Reino da Sicília (Rogério II)",0)
# Oriente
bl("KWA=[(","KWG=","KWA=[('1125-1126','Corásmia (Qutb al-Din Muhammad)'),('1127-1149','Corásmia (Atsiz)')]; ")
bl("GHU=[(","SAN=","GHU=[('1125-1145','Reino Ghúrida (Izz al-Din Husayn)'),('1146-1148','Reino Ghúrida (Sayf al-Din Suri)'),('1149','Reino Ghúrida (Ala al-Din Husayn)')]; ")
bl("SJI=[(","NIS=","SJI='Sultanato Seljúcida do Iraque'; MOS=[('1125-1126','Mosul (Aqsunqur al-Bursuqi)'),('1127-1145','Império Zênguida (Imad al-Din Zengi)'),('1146-1149','Mosul (zênguidas)')]; ZHA=[('1127-1145','Império Zênguida (Imad al-Din Zengi)'),('1146-1149','Império Zênguida (Nur al-Din)')]; ")
i=t.index("cada('cauc'"); j=t.index("cada('basra'"); k=t.index("CBK='Cabul"); tr=t[j:k]
t=t[:j]+tr.replace("'mo_':'Mosul (zênguidas)'","'mo_':MOS").replace("'lu':'Mosul (zênguidas)'","'lu':MOS").replace("'er_':'Erbil (begteginidas)'","'er_':[('1125-1144','Mosul e Erbil'),('1145-1149','Erbil (begteginidas)')]")+t[k:]
# SJI, MOS e ZHA precisam existir antes da região do Cáucaso
i=t.index("SJI='Sultanato"); j=t.index("NIS=",i); d=t[i:j]; t=t[:i]+t[j:]; t=t.replace("MSC='Mascate e Omã'",d.rstrip('; ')+"\nMSC='Mascate e Omã'",1)
r("'kk':'Canato Caracânida (vassalo dos Kara Khitai)'","'ko':'Canato Caracânida Oriental','kk':[('1125-1140','Canato Caracânida (vassalo seljúcida)'),('1141-1149','Canato Caracânida (vassalo dos Kara Khitai)')]")
r("'ca_':'Carlucos (vassalos dos Kara Khitai)'","'ca_':[('1125-1133','Carlucos'),('1134-1149','Carlucos (vassalos dos Kara Khitai)')]")
i=t.index("cada('anat'"); j=t.index('\n',i); a=t[i:j]
a=a.replace("'da_':'Danismêndidas de Malatya'","'dm_':[('1125-1133','Emirado Danismêndida (Emir Ghazi)'),('1134-1141','Emirado Danismêndida (Mehmed)'),('1142','Emirado Danismêndida (Mehmed)')],'ed_':[('1125-1130','Condado de Edessa (Joscelino I)'),('1131-1149','Condado de Edessa (Joscelino II)')],'gb_':'Trebizonda (Constantino Gabras)','da_':'Danismêndidas de Malatya'").replace("'mo_':'Mosul (zênguidas)'","'mo_':MOS").replace("'cl':'Reino Armênio da Cilícia'","'cl':[('1125-1128','Armênios da Cilícia (Toros I)'),('1129-1136','Armênios da Cilícia (Leão I)'),('1145-1149','Armênios da Cilícia (Toros II)')]").replace("'mk_':'Mengujekidas de Erzincan'","'mk_':[('1125-1141','Mengujekidas'),('1142-1149','Mengujekidas de Erzincan')]")
q=a.index("'zh_':[("); a=a[:q]+"'zh_':ZHA"+a[a.index("]",q)+1:]; assert "'dm_'" in a and "'gb_'" in a and "Toros II" in a; t=t[:i]+a+t[j:]
# Índia e Ceilão
r("pl_='Reino Pala (Bihar)'","pl_='Império Pala',vr_='Vanga (dinastia Varman)',vw_='Vengi (sob os Chalukyas de Kalyani)'")
bl("'pn_':[(",",'dk_'","'pn_':[('1125-1131','Reino de Polonnaruwa (Vikramabahu I)'),('1132-1149','Reino de Polonnaruwa (Gajabahu II)')]")
r("'dk_':'Dakkhinadesa (Parakramabahu)'","'dk_':[('1125-1139','Dakkhinadesa (príncipes locais)'),('1140-1149','Dakkhinadesa (Parakramabahu)')]")
# Magrebe e Iêmen
bl("'si':[('1150-1153'","]}","'si':[('1135-1149','Reino da África (Rogério II da Sicília)')],'zi_':'Reino Zirida (Mahdia)','gj_':'Gabès (Banu Jami)'"+",'av_':AVR,'al_':ALH@@")
r('ALH@@]}','ALH}')
r("MGR={","AVR=[('1125-1142','Império Almorávida (Ali ibn Yusuf)'),('1143-1147','Império Almorávida (Tashfin e sucessores)')]; ALH=[('1125-1129','Almóadas (Ibn Tumart)'),('1130-1149','Califado Almóada (Abd al-Mumin)')]; MGR={")
i=t.index("cada('mar'"); j=t.index("MGR={"); q=t.rindex('\n',0,j)
ln=t[q+1:t.index('\n',j)]
# a linha das constantes do Magrebe vai para antes da região de Marrocos
u=ln[:ln.index("cada(")] if "cada(" in ln else ln+'\n'
if i<j:
    t=t.replace(u,'',1); i=t.index("cada('mar'"); q=t.rindex('\n',0,i); t=t[:q+1]+u.rstrip('; ')+'\n'+t[q+1:]
r("{'al_':'Califado Almóada','zy':'Reino Zianida de Tlemcen','mq'","{'av_':AVR,'al_':ALH,'zy':'Reino Zianida de Tlemcen','mq'")
r("**MGR,'al_':'Califado Almóada'","**MGR",0)
r("'hm_':'Sanaa (hamdânidas)'","'sy_':'Reino Sulayhida (rainha Arwa)','hm_':'Sanaa (hamdânidas)'")
r("zg='Reino Zagwe'","zg=[('1125-1136','Reino da Etiópia (fim da dinastia axumita)'),('1137-1149','Reino Zagwe')]") if "zg='Reino Zagwe'" in t else print('zg?')
sobra=[(n+1,l[:140]) for n,l in enumerate(t.split('\n')) if re.search(r"'11(5\d|6\d|7[0-4])",l)]; print('ainda com anos de 1150-1174:',sobra)
open('zonas67.py','w').write(t)
