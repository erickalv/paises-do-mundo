"""Nomes do historical-basemaps usados por gen-hbgaps.py: nome no hb -> (nome em português, anos, estado).

Anos conferidos em en.wikipedia (infobox ou abertura do artigo), em 1/12/2026. Datas por século contam só a parte
certa (fundado "no séc. XIII" = 1300; abandonado "no séc. XVI/XVII" = 1500). Estados (estado=True) aparecem também
antes do primeiro mapa em que estão, desde o começo conferido. Sem data de fim conferida, nada do mapa de 1880 passa
de 1884 (Conferência de Berlim). None = povo ou grupo, só nos anos dos mapas do hb.
"""
INF = 10 ** 6
B84 = [[-INF, 1884]]
POL = {
    # África Ocidental
    "Ghana": ("Império do Gana", [[300, 1203]], True),              # Ghana Empire: c. 300; Sosso em 1203
    "Takrur": ("Reino de Tekrur", [[500, 1456]], True),             # Takrur: c. 500 – c. 1456
    "Tekrur": ("Reino de Tekrur", [[500, 1456]], True),
    "Mali": ("Império do Mali", [[1235, 1610]], True),              # Mali Empire: c. 1235–1610
    "Songhai": ("Império Songai", [[1464, 1591]], True),            # Songhai Empire: Sonni c. 1464; Askia até 1591
    "Kanem-Bornu": ("Império de Kanem-Bornu", [[700, 1902]], True), # Kanem–Bornu Empire: c. 700–1902
    "Kanem": ("Império de Kanem-Bornu", [[700, 1902]], True),
    "Hausa States": ("Estados hauçás", [[-INF, 1808]], False),      # Hausa Kingdoms: conquistados por Usman dan Fodio em 1808
    "Mossi States": ("Reinos mossis", [[1100, 1896]], True),        # Mossi Kingdoms: séc. XI; França em 1896
    "Segu": ("Império Bambara de Segu", [[1712, 1861]], True),      # Segou (Bamana) Empire: 1712–1861
    "Sokoto Caliphate": ("Califado de Sokoto", [[1804, 1903]], True),  # 21/fev/1804 – Burmi, 27/jul/1903
    "Fulani Empire": ("Califado de Sokoto", [[1804, 1903]], True),
    "Benin": ("Reino do Benim", [[1180, 1897]], True),              # Kingdom of Benin: 1180; Reino Unido em 1897
    "Oyo": ("Império de Oió", [[1300, 1835]], True),                # Oyo Empire: fundação estimada em 1300; Oyo-Ile destruída em 1835
    "Kong Empire": ("Império de Kong", [[1710, 1898]], True),       # Kong Empire: 1710–1898
    "Tukular Caliphate": ("Império Tuculor", [[1852, 1903]], True), # Toucouleur Empire: 1852–1903
    "Asante": ("Império Axânti", [[1701, 1901]], True),             # Ashanti Empire: 1701; colônia da Coroa em 1901
    "Dahomey": ("Reino do Daomé", [[1600, 1904]], True),            # Kingdom of Dahomey: c. 1600–1904
    "Akan": ("Estados acãs", None, False),
    "Borgu States": ("Estados de Borgu", B84, False),
    "West African cereal farmers": ("Agricultores de cereais da África Ocidental", None, False),
    "Tuareg Nomadic Tribes": ("Tuaregues", None, False),
    "Touareg": ("Tuaregues", None, False),
    "Berber Tribes": ("Tribos berberes", None, False),
    "Almoravid dynasty": ("Império Almorávida", [[1059, 1147]], True),  # Almoravid dynasty: anos 1050; almóadas em 1147
    # África Central e Austral
    "Bantu peoples": ("Povos bantos", None, False),
    "Khoisan": ("Povos coissãs", None, False),
    "Luba": ("Império Luba", [[-INF, 1889]], False),                # Luba Empire: fundação "?"; 1889
    "Lunda": ("Império Lunda", [[1700, 1887]], True),               # Lunda Empire: séc. XVII–1887
    "Mwenemutapa": ("Reino de Mutapa", [[1500, 1884]], True),       # Kingdom of Mutapa: séc. XV–1884
    "Great Zimbabwe": ("Reino do Zimbábue", [[1300, 1500]], True),  # Kingdom of Zimbabwe: séc. XIII; abandono séc. XVI/XVII
    "Rozwi": ("Império Rozvi", [[1683, 1866]], True),               # Rozvi Empire: c. 1683–1866
    "Congo": ("Reino do Congo", [[1390, 1857]], True),              # Kingdom of Kongo: soberano 1390–1857
    "Lozi": ("Reino Lozi (Barotselândia)", [[1700, 1840], [1864, 1884]], True),  # Barotseland: séc. XVII – c. 1840; 1864–1899
    "Barotse": ("Reino Lozi (Barotselândia)", [[1700, 1840], [1864, 1884]], True),
    "Kazembe": ("Reino de Kazembe", [[1740, 1884]], True),          # Kazembe: c. 1740
    "Yeke": ("Reino Yeke (Garanganze)", [[1856, 1891]], True),      # Yeke Kingdom: c. 1856–1891
    "Kuba": ("Reino Kuba", [[1625, 1884]], True),                   # Kuba Kingdom: 1625–1884
    "Ndongo": ("Reino do Ndongo", [[1518, 1683]], True),            # Kingdom of Ndongo: 1518–1683
    "Zulu": ("Reino Zulu", [[1816, 1887]], True),                   # Zulu Kingdom: Shaka em 1816; protetorado britânico em 1887
    "Teke": ("Reino Tio (Anziku)", [[1400, 1880]], True),           # Tio (Anziku) Kingdom: séc. XIV–1880
    "Nguni": ("Povos nguni", B84, False),
    "Shona": ("Povos xonas", B84, False),
    # África Oriental e Chifre
    "Makkura": ("Reino da Macúria", [[500, 1365]], True),           # Makuria: séc. V; desintegração em 1365
    "Alwa": ("Reino de Alódia", [[569, 1500]], True),               # Alodia: 569 – c. 1500
    "Funj": ("Sultanato Funje", [[1504, 1821]], True),              # Funj Sultanate: 1504 – 14/jun/1821
    "Darfur": ("Sultanato de Darfur", [[1600, 1874]], True),        # Sultanate of Darfur: meados do séc. XVI–1874
    "Adal": ("Sultanato de Adal", [[1415, 1577]], True),            # Adal Sultanate: 1415–1577
    "Ifat": ("Sultanato de Ifat", [[1275, 1403]], True),            # Ifat Sultanate: 1275–1403
    "Shoa": ("Sultanato de Xoa", [[896, 1286]], True),              # Sultanate of Shewa: 896–1286
    "Awsa": ("Sultanato de Aussa", [[1734, 1884]], True),           # Aussa Sultanate: 1734–1936
    "Rwanda": ("Reino de Ruanda", [[1650, 1897]], True),            # Kingdom of Rwanda: c. 1650; independente até 1897
    "Burundi": ("Reino do Burundi", [[1680, 1884]], True),          # Kingdom of Burundi: c. 1680
    "Buganda": ("Reino de Buganda", [[1400, 1884]], True),          # Kingdom of Buganda: séc. XII/XIII/XIV
    "Bunyoro": ("Reino de Bunyoro", [[1600, 1884]], True),          # Bunyoro: séc. XVI
    "Nkore": ("Reino de Ankole", [[1478, 1884]], True),             # Ankole: 1478
    "Sultanate of Zanzibar": ("Sultanato de Zanzibar", [[1856, 1884]], True),  # Sultanate of Zanzibar: 1856–1964
    "Mirambo Unyanyembe Ukimbu": ("Reino de Mirambo (Unyanyembe)", [[1860, 1884]], True),  # Mirambo: reinado 1860–1884
    "Sultanate of Utetera": ("Estado de Tippu Tip (Utetera)", [[1860, 1894]], True),  # Tippu Tip's state: 1860–1894
    "Islamic city-states": ("Cidades-Estado suaílis", None, False),
    "Oromo": ("Oromos", None, False),
    "Somalia": ("Clãs somalis", None, False),
    "Arabs": ("Tribos árabes", None, False),
    # Ásia
    "Kimek-Kipchak khaganate": ("Confederação Kimek-Kipchak", [[880, 1035]], True),  # 880–1035
    "Karkhanids": ("Canato Caracânida", [[840, 1212]], True),       # Kara-Khanid Khanate: 840–1212
    "Ghaznavid Emirate": ("Império Gaznévida", [[977, 1186]], True),  # Ghaznavid dynasty: 977–1186
    "Liao": ("Dinastia Liao", [[916, 1125]], True),                 # Liao dynasty: 916–1125
    "Kara Khitai Khaganate": ("Canato Kara-Khitai", [[1124, 1218]], True),  # Qara Khitai: 1124–1218
    "Mongols": ("Tribos mongóis", None, False),
    "Mongol Empire": ("Império Mongol", [[1206, 1294]], True),      # Mongol Empire: 1206; dividido em 1294
    "Great Khanate": ("Dinastia Yuan", [[1271, 1368]], True),       # Yuan dynasty: 1271–1368
    "Chagatai Khanate": ("Canato de Chagatai", [[1266, 1347]], True),  # independente 1266–1347
    "White Horde": ("Horda Branca", [[1225, 1446]], True),          # White Horde: c. 1225–1446
    "Khanate of the Golden Horde": ("Horda de Ouro", [[1242, 1395]], True),  # Golden Horde: 1242 (volta de Batu); Tokhtamysh derrotado por Timur em 1395 (en.wikipedia "Golden Horde", "White Horde": reunificada por Tokhtamysh em 1378)
    "Oirat Confederation": ("Confederação Oirate", [[1399, 1634]], True),  # Four Oirat: 1399–1634
    "Quazaq Khanate": ("Canato Cazaque", [[1465, 1847]], True),     # Kazakh Khanate: c. 1465–1847
    "Khiva Khanate": ("Canato de Khiva", [[1511, 1920]], True),     # Khanate of Khiva: 1511–1920
    "Bukara Khanate": ("Canato de Bukhara", [[1501, 1785]], True),  # Khanate of Bukhara: 1501–1785
    "Bokhara Khanate": ("Canato de Bukhara", [[1501, 1785]], True),
    "Afghanistan": ("Império Durrani", [[1747, 1823]], True),       # Durrani Empire: 1747–1823
    "central Asian khanates": ("Canatos da Ásia Central", None, False),
    "Ainu": ("Ainus", None, False),
    "Ainus": ("Ainus", None, False),
    "Itelmen": ("Itelmenes", None, False),
    "Taiwanese Tribes": ("Povos aborígenes de Taiwan", None, False),
    "Taiwan": ("Povos aborígenes de Taiwan", None, False),
    "minor Hindu and Buddhist states": ("Pequenos reinos hindus e budistas", None, False),
    "minor Hindu and Buddhist kingdoms": ("Pequenos reinos hindus e budistas", None, False),
    "minor Hindu kingdoms": ("Pequenos reinos hindus e budistas", None, False),
    "Malaysian Islamic states": ("Sultanatos malaios", None, False),
    "Malays": ("Malaios", None, False),
    "Papuans": ("Povos papuas", None, False),
    "Papua New Guinea": ("Povos papuas", None, False),
}
