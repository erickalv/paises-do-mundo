import re
t=open('../b62/zonas62.py').read(); n0=0
def r(a,b,c=1):
    global t
    assert t.count(a)>=1,a; t=t.replace(a,b) if c==0 else t.replace(a,b,c)
r('1250-1274 (linha solta)','1225-1249 (linha solta)'); r('pontos62.txt','pontos63.txt',0)
r('<=1274<=','<=1249<='); r('D[1274]','D[1249]')
r("{'gw':[('1250-1257','Gwynedd (Llywelyn ap Gruffudd)'),('1258-1274','Principado de Gales (Llywelyn ap Gruffudd)')]}","{'gw':[('1225-1239','Gwynedd (Llywelyn, o Grande)'),('1240-1245','Gwynedd (Dafydd ap Llywelyn)'),('1246-1249','Gwynedd (Owain e Llywelyn ap Gruffudd)')]}")
i=t.index("GVN=[("); j=t.index("DKN='Galícia (Dmytro Dedko)'")
t=t[:i]+"""GVN=[('1225-1229 1231-1233 1235-1237','Volínia (Daniel)'),('1230 1234 1238-1249','Galícia e Volínia (Daniel)')]; PLR='Cracóvia e Sandomierz (Boleslau V)'; LTI='Lituânia (duques independentes)'; GDL_=[('1225-1235',LTI),('1236-1249',GDL)]; LRD.append(LTI)
LSZ='Cracóvia e Sandomierz (Leszek, o Branco)'; KRN=[('1225-1226',LSZ),('1227',PLR),('1228','Cracóvia (Ladislau III)'),('1229-1231 1241-1242','Cracóvia (Conrado da Mazóvia)'),('1232-1237','Cracóvia (Henrique, o Barbudo)'),('1238-1240','Cracóvia (Henrique II, o Piedoso)'),('1243-1249',PLR)]
SDN=[('1225-1226',LSZ),('1227',PLR),('1228-1229 1232-1242','Sandomierz (Boleslau V)'),('1230-1231','Sandomierz (Conrado da Mazóvia)'),('1243-1249',PLR)]; MZN=[('1225-1246','Mazóvia e Cujávia (Conrado I)'),('1247-1249',MZD)]
GPN=[('1225-1228','Grande Polônia (Ladislau III)'),('1229-1238','Grande Polônia (Ladislau Odonic)'),('1239-1249','Grande Polônia (Przemysl I e Boleslau, o Piedoso)')]; """+t[j:]
i=t.index("LES_={"); j=t.index("cada('les',lambda y:u(y,LRD+[HOO]")
t=t[:i]+"""PRN=[('1225-1241','Prussianos (clãs independentes)'),('1242-1249','Prussianos (em revolta)')]; HOZL=[('1225-1241',IMG),('1242-1249',HOO)]; LRD+=[IMG,CUM]
LES_={'kr':KRN,'kp':SDN,'kv_':SDN,'gp':GPN,'si_':[('1234-1237 1241-1243','Grande Polônia (duques da Silésia)'),('1238-1240','Grande Polônia (duques da Silésia)')],'kj':'Cujávia, Sieradz e Łęczyca (Casimiro I)','pmr':'Pomerélia (Swantopolk II)','pr':PRN,'sb_':'Sambianos (prussianos)','sud':'Sudóvios (iotvíngios)','pk1':'Nadruvianos e escalovianos','pk_':'Principado de Polotsk','vt':'Principado de Vitebsk','tu':'Principado de Turov e Pinsk','mk':'Principado de Minsk','hd':HOZL,'cu':CUM,'kv':[('1225-1239','Principado de Kiev'),('1240-1249','Principado de Kiev (vassalo da Horda)')],'cg':'Chernigov e Novgorod-Severski','bk':'Principado de Briansk','pe_':'Principado de Pereiaslavl','br_':'Principados da Rutênia Negra (Novogródek e Grodno)','p':KRN,'mz':MZN,'gv':GVN,'gm_':'Galícia (Mstislav, o Audaz)','ga':'Galícia (André da Hungria)','gc':'Galícia (príncipes de Chernigov)','dk':DKN}
"""+t[j:]
r("for q in ('kp','kv_','gp','kj','pmr','bd','pr','sud','pk1','gv')","for q in LES_ if q not in ('p','mz','hd')",0)
r("'k':OTT,'op':'Terras de Vladislau de Opole','p':PLR,'gl':'Grande Polônia (duques de Głogów)'","'k':OTT,'mz':MZN,'p':KRN"); r("'l':GDL_,'mz':MZD,'p':PLR,'hd':HOO,'gv':GVN,'dk':DKN}","'l':GDL_,'mz':MZN,'p':KRN,'hd':HOZL}")
r("[GDL,MIN]","[GDL,LTI]"); r("'c':RUSN,**LES_","'c':RUSN,**LES_")
r("HUG={","HUG={'mo':'Hungria (ocupação mongol)','bg':'Império Búlgaro (João Asen II)',"); r("'bu':BGA","'bu':'Império Búlgaro (João Asen II)'")
r("'ac':'Principado da Acaia (Guilherme II)'","'mv':'Monemvasia (arcontes gregos)','ac':[('1225-1228','Principado da Acaia (Godofredo I)'),('1229-1245','Principado da Acaia (Godofredo II)'),('1246-1249','Principado da Acaia (Guilherme II)')]")
r("BIZL=[('1250-1260',NICE),('1261-1274',BIZ)]; BUL_=['Império Búlgaro (Miguel II Asen)','Império Búlgaro (Mitso Asen)','Império Búlgaro (Constantino Tikh)']","BIZL=NICE; TSS='Império de Tessalônica (Teodoro)'; BUN=[('1225-1240','Império Búlgaro (João Asen II)'),('1241-1245','Império Búlgaro (Calimã I)'),('1246-1249','Império Búlgaro (Miguel II Asen)')]; BUL_=[q[1] for q in BUN]")
r("[VEN,SRK,BIZ,NICE,EPM,","[VEN,SRK,BIZ,NICE,EPM,TSS,"); r("'ab':[('1250-1271','Senhores albaneses'),('1272-1274','Senhores albaneses (sob os Anjou)')]","'te':TSS,'bg':BUN,'ab':'Senhores albaneses'")
r("ILKL=[('1250-1255',IMG),('1256-1274',ILK)]; CGTL=[('1250-1260',IMG),('1261-1274',CGT)]","ILKL=IMG; CGTL=IMG; KWA='Império Corásmio (Jalal al-Din)'; INT='Sistão (Inaltigin)'; GEO_='Reino da Geórgia'")
r("{'il':ILKL,'sh':TIM,'jl':JLI,'mk':MKW,","{'il':ILKL,'kw':KWA,'ge':GEO_,'sh':TIM,'jl':JLI,'mk':MKW,"); r("u(y,[PER,AQ,ILK,IMG],'AZE ARM IRN GEO')","u(y,[PER,AQ,ILK,IMG,GEO_],'AZE ARM IRN')")
r("""{'ab':'Califado Abássida',"lu":"Mosul (Badr al-Din Lu'lu' e filhos)",""","""{'ab':'Califado Abássida','er_':'Erbil (Gökböri)','as_':'Aiúbidas da Jazira (Al-Ashraf Musa)','lu':[('1225-1233','Mosul (zênguidas)'),('1234-1249',"Mosul (Badr al-Din Lu'lu' e filhos)")],""")
r("[MOG,MOI,PER,LOD,HTI,UZH],'AFG'),{","[MOG,MOI,PER,LOD,HTI,UZH],'AFG'),{'ql':'Ghazni e Bamiyan (qarlughidas)','in_':INT,")
r("'IRN'),{'ab':'Califado Abássida',","'IRN'),{'kw':KWA,'isf':'Isfahan (senhores locais)','in_':INT,'ab':'Califado Abássida',")
r("{'ru':[('1250-1255','Sultanato de Rum (vassalo dos mongóis)'),('1256-1274','Sultanato de Rum (vassalo dos ilcãs)')],'ayd':'Aiúbidas de Damasco e Alepo (An-Nasir Yusuf)'","{'ru':[('1225-1242','Sultanato de Rum'),('1243-1249','Sultanato de Rum (vassalo dos mongóis)')],'mk_':'Mengujekidas de Erzincan','sl_':'Erzurum (ramo seljúcida)','ah':'Artúquidas de Harput','aq_':'Artúquidas de Hasankeyf e Amid','as_':'Aiúbidas da Jazira (Al-Ashraf Musa)','ea':'Sultanato Aiúbida do Egito','ge':GEO_,'zg_':'Cizre (zênguidas)','la':'Império Latino','ayd':'Aiúbidas de Alepo'")
r("dict(dv='Reino Deva","dict(qb='Multan e Uch (Qabacha)',gw_='Gwalior (pariharas)',sn_='Reino dos Sena (Vikrampur)',sk_='Reino Solanki de Guzerate',dv='Reino Deva"); r("ct_=CGTL","ct_=IMG")
r("{'a':'Reino Ahom (Assam)',","{'mb':'Chefias do alto Assam (morans e borahis)','a':'Reino Ahom (Assam)',")
r("'mg':'Jaffna (Kalinga Magha)'","'mg':[('1225-1235','Reino de Polonnaruwa (Kalinga Magha)'),('1236-1249','Jaffna (Kalinga Magha)')]")
r("{'tn':'Đại Việt (dinastia Trần)'","{'ly':'Đại Việt (dinastia Lý)','tn':'Đại Việt (dinastia Trần)'"); r("[TRI,MQN,'Đại Việt (dinastia Trần)','Champa']","[TRI,MQN,'Đại Việt (dinastia Trần)','Đại Việt (dinastia Lý)','Champa']")
r("cada('tun',NE['TUN'],{'h':HAF","cada('tun',NE['TUN'],{'al_':'Califado Almóada','h':HAF"); r("'DZA').intersection(box(-3.2,29.2,9,38))),{","'DZA').intersection(box(-3.2,29.2,9,38))),{'al_':'Califado Almóada',"); r("cada('fezzan',NE['LBY'],{","cada('fezzan',NE['LBY'],{'al_':'Califado Almóada',")
r("{'z':IEM,'rs':","{'ay_':'Iêmen aiúbida (Al-Masud Yusuf)','z':IEM,'rs':"); r("OESTE_=dict(gao=","OESTE_=dict(sos='Império Sosso',gao=")
t=t.replace('POLR=(tem',"CUM='Cumânia (confederação cumana)'; POLR=(tem",1)
# ordem: LTI e CUM usados em LRD antes de les
open('zonas63.py','w').write(t)
