REMENDA_ATE=1917
def crenca(n,ult,r):
    """até o ano ult a religião do território n (nome atual) é r"""
    v=E[de31[n]]; d={y:q[2] for q in v.get('r') or [] for y in range(q[0],q[1]+1)}
    for y in range(A,ult+1): d[y]=r
    v['r']=junta(d)
for _n,_u,_v,_t,_r in (('Sultanato dos Majeerteen',1499,'Clãs majerteens','Clãs',None),
    ('Quirguizes do Pamir Oriental',1599,'Pamir Oriental (pastores, sem Estado)','Terra sem governo',None),   # os quirguizes chegam ao Pamir no séc. XVII
    ('Sultanato de Kutai',1574,'Reino de Kutai Kartanegara','Reino','Hinduísmo'),   # islã por volta de 1575
    ('Sultanato de Banjar',1525,'Reino de Negara Daha','Reino','Hinduísmo'),   # Suriansyah, primeiro sultão, em 1526
    ('Sultanato de Buton',1541,'Reino de Buton','Reino','Hinduísmo'),   # Murhum convertido por volta de 1542
    ('Sultanato de Berau',1599,'Reino de Berau','Reino','Religiões tradicionais'),
    ('Reino de Akwamu',1599,'Acãs de Akwamu (chefias)','Chefias',None),   # Estado só a partir do fim do séc. XVI
    ('Kokonor (mongóis)',1508,'Kokonor (tibetanos e mongóis locais)','Povos independentes',None),   # Ibrahim e Arbus Khan entram na região por volta de 1509
    ('Mongóis Khalkha',1542,'Yuan do Norte (mongóis do norte)','Canato (Yuan do Norte)',None),   # os khalkhas só são um domínio à parte com Geresenje, depois de Dayan Khan (m. 1517 ou 1543)
    ('Império Luba',1584,'Chefias lubas','Chefias',None),   # o império é datado de c. 1585
    ('Reino de Deogarh (gonds)',1579,'Chefias gonds de Deogarh','Chefias',None),   # Jatba, c. 1580
    ('Reino de Sambalpur',1569,'Reino de Patna (chauhans)','Reino',None),   # Balaram Dev separa Sambalpur de Patna por volta de 1570
    ('Principados malaios da costa leste de Sumatra (Deli, Langkat, Asahan e outros)',1629,'Costa leste de Sumatra (chefias malaias e bataks)','Chefias',None),   # Deli e Asahan são do séc. XVII
    ('Bahamas',1512,'Bahamas (lucaios)','Povos indígenas','Religiões tradicionais')):
    antes(_n,_u,_v,_t)
    if _r: crenca(_n,_u,_r)
B[:]=[f for f in B if not (f['e']=='c-reino-de-chipre-veneza' and f['y1']<=1488)]   # bases britânicas de hoje: seguiam o reino de Chipre
for _v in E.values():   # os Bani Khalid só dominam o leste da Arábia a partir de 1669
    if _v['nomes'][0][2]=='Costa do Cuaite (tribo Bani Khalid)': _v['nomes'][0][2]='Costa do Cuaite (tribos árabes)'
