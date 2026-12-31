I = ['es', 'en', 'fr', 'it', 'zh']
P = lambda *a: dict(zip(I, a))
# Frases: cómo pedir algo en español. "es" es lo que se dice en voz alta.
FRASES = [dict(g=g, **P(*t)) for g, t in [
 ('basico', ('Hola, buenos días', 'Hello, good morning', 'Bonjour', 'Buongiorno', '你好，早上好')),
 ('basico', ('Por favor', 'Please', 'S’il vous plaît', 'Per favore', '请')),
 ('basico', ('Muchas gracias', 'Thank you very much', 'Merci beaucoup', 'Grazie mille', '非常感谢')),
 ('basico', ('¿Habla inglés?', 'Do you speak English?', 'Parlez-vous anglais ?', 'Parla inglese?', '您会说英语吗？')),
 ('basico', ('No entiendo', 'I don’t understand', 'Je ne comprends pas', 'Non capisco', '我听不懂')),
 ('basico', ('¿Dónde está el baño?', 'Where is the restroom?', 'Où sont les toilettes ?', 'Dov’è il bagno?', '洗手间在哪里？')),
 ('mover', ('¿Cuánto cuesta el viaje a la Terminal Marítima?', 'How much is the ride to the cruise terminal?', 'Combien coûte la course jusqu’au terminal de croisières ?', 'Quanto costa la corsa fino al terminal crociere?', '到邮轮码头多少钱？')),
 ('mover', ('Lléveme a esta dirección, por favor', 'Take me to this address, please', 'Emmenez-moi à cette adresse, s’il vous plaît', 'Mi porti a questo indirizzo, per favore', '请带我去这个地址')),
 ('mover', ('Pare aquí, por favor', 'Stop here, please', 'Arrêtez-vous ici, s’il vous plaît', 'Si fermi qui, per favore', '请在这里停')),
 ('mover', ('Tengo que regresar al barco a tiempo', 'I have to get back to the ship on time', 'Je dois retourner au bateau à l’heure', 'Devo tornare alla nave in orario', '我必须准时回到船上')),
 ('comer', ('La carta, por favor', 'The menu, please', 'La carte, s’il vous plaît', 'Il menù, per favore', '请给我菜单')),
 ('comer', ('¿Es muy picante?', 'Is it very spicy?', 'Est-ce très épicé ?', 'È molto piccante?', '很辣吗？')),
 ('comer', ('Soy alérgico a los mariscos', 'I am allergic to seafood', 'Je suis allergique aux fruits de mer', 'Sono allergico ai frutti di mare', '我对海鲜过敏')),
 ('comer', ('La cuenta, por favor', 'The bill, please', 'L’addition, s’il vous plaît', 'Il conto, per favore', '请结账')),
 ('comprar', ('¿Cuánto cuesta?', 'How much is it?', 'Combien ça coûte ?', 'Quanto costa?', '多少钱？')),
 ('comprar', ('¿Acepta tarjeta?', 'Do you take cards?', 'Vous acceptez la carte ?', 'Accetta la carta?', '可以刷卡吗？')),
 ('urgente', ('¡Ayuda!', 'Help!', 'À l’aide !', 'Aiuto!', '救命！')),
 ('urgente', ('Llame a una ambulancia', 'Call an ambulance', 'Appelez une ambulance', 'Chiami un’ambulanza', '请叫救护车')),
 ('urgente', ('Me robaron', 'I was robbed', 'On m’a volé', 'Mi hanno derubato', '我被抢了')),
 ('urgente', ('Estoy perdido, necesito ayuda', 'I am lost, I need help', 'Je suis perdu, j’ai besoin d’aide', 'Mi sono perso, ho bisogno di aiuto', '我迷路了，需要帮助')),
 ('urgente', ('Necesito un médico', 'I need a doctor', 'J’ai besoin d’un médecin', 'Ho bisogno di un medico', '我需要看医生')),
]]
TELEFONOS = [
 dict(id='911', tel='911', n=P('Emergencias: policía, ambulancia y bomberos', 'Emergencies: police, ambulance, fire', 'Urgences : police, ambulance, pompiers', 'Emergenze: polizia, ambulanza, vigili del fuoco', '紧急求助：警察、救护车、消防')),
 dict(id='078', tel='078', n=P('Asistencia turística y Ángeles Verdes en carretera', 'Tourist helpline and Green Angels roadside help', 'Assistance touristique et dépannage routier Ángeles Verdes', 'Assistenza turistica e soccorso stradale Ángeles Verdes', '旅游援助热线及“绿色天使”道路救援')),
 dict(id='capta', tel='7444849800', wa='527443260512', n=P('CAPTA: Centro de Atención y Protección al Turista', 'CAPTA: Acapulco tourist protection centre', 'CAPTA : centre de protection des touristes d’Acapulco', 'CAPTA: centro di protezione del turista di Acapulco', 'CAPTA：阿卡普尔科游客保护中心'), f=['Gobierno de Acapulco', '2024-11']),
 dict(id='pc', tel='7444838328', n=P('Protección Civil de Acapulco', 'Acapulco Civil Protection', 'Protection civile d’Acapulco', 'Protezione civile di Acapulco', '阿卡普尔科民防局'), f=['Gobierno de Acapulco', '']),
 dict(id='bomberos', tel='7444844122', n=P('Bomberos de Acapulco', 'Acapulco Fire Department', 'Pompiers d’Acapulco', 'Vigili del fuoco di Acapulco', '阿卡普尔科消防局'), f=['Gobierno de Acapulco', '']),
]
CONSULADOS = [
 dict(pais='US', tel='+525525792000', n=P('Estados Unidos (embajada)', 'United States (embassy)', 'États-Unis (ambassade)', 'Stati Uniti (ambasciata)', '美国（大使馆）'), url='https://travel.state.gov/en/international-travel/travel-advisories/mexico.html'),
 dict(pais='CA', tel='+525557249794', n=P('Canadá (agencia en Acapulco)', 'Canada (agency in Acapulco)', 'Canada (agence à Acapulco)', 'Canada (agenzia ad Acapulco)', '加拿大（阿卡普尔科领事代办处）'), url='https://travel.gc.ca/destinations/mexico'),
 dict(pais='CA', tel='+16139968885', n=P('Canadá (urgencias 24 h)', 'Canada (24 h emergencies)', 'Canada (urgences 24 h)', 'Canada (emergenze 24 h)', '加拿大（24小时紧急）'), url='https://travel.gc.ca/assistance/emergency-assistance'),
 dict(pais='FR', tel='+525591719700', n=P('Francia (consulado general)', 'France (consulate general)', 'France (consulat général)', 'Francia (consolato generale)', '法国（总领事馆）'), url='https://mx.diplomatie.gouv.fr/es/en-cas-durgence'),
 dict(pais='IT', tel='+525555963655', n=P('Italia (embajada)', 'Italy (embassy)', 'Italie (ambassade)', 'Italia (ambasciata)', '意大利（大使馆）'), url='https://ambcittadelmessico.esteri.it/'),
 dict(pais='CN', tel='+525556162129', n=P('China (embajada)', 'China (embassy)', 'Chine (ambassade)', 'Cina (ambasciata)', '中国（大使馆）'), url='http://mx.china-embassy.gov.cn/'),
]
CAMARAS = [
 dict(id='condesa', lat=16.8560, lon=-99.8687, n='Playa Condesa', url='https://webcamsdemexico.com/webcam/acapulco-condesa/', de='Webcams de México'),
 dict(id='morro', lat=16.8580, lon=-99.8734, n='Playa El Morro', url='https://webcamsdemexico.com/webcam/acapulco-playa-el-morro/', de='Webcams de México'),
 dict(id='marina', lat=16.8406, lon=-99.9091, n='Marina de Acapulco', url='https://webcamsdemexico.com/webcam/acapulco-marina/', de='Webcams de México'),
]
CRUCEROS = dict(f=['cruisedig.com', '2026-12-30'], l=[
 ['2027-01-08', 'Carnival Firenze', '08:00', '17:00'], ['2027-01-09', 'Seven Seas Grandeur', '08:00', '17:00'], ['2027-01-16', 'Oceania Vista', '07:00', '14:00'],
 ['2027-02-16', 'Seven Seas Prestige', '07:00', '18:00'], ['2027-02-17', 'Norwegian Star', '10:00', '18:00'], ['2027-04-12', 'Amadea', '08:00', '17:00'],
 ['2027-04-13', 'Carnival Legend', '08:00', '17:00'], ['2027-04-22', 'Norwegian Bliss', '07:00', '17:00'], ['2027-05-29', 'Azamara Quest', '13:00', '20:00'],
 ['2027-10-04', 'Norwegian Joy', '07:00', '18:00'], ['2027-10-23', 'Norwegian Bliss', '09:00', '18:00'], ['2027-11-04', 'Oceania Vista', '08:00', '17:00'],
])
CONSEJOS = dict(
 sismo=P('Conserva la calma y aléjate de ventanas. En la playa, si el sismo es fuerte o largo, sube de inmediato a un lugar alto: no esperes aviso de tsunami. No uses elevadores.',
         'Stay calm and move away from windows. On the beach, if the shaking is strong or long, go to high ground at once: do not wait for a tsunami warning. Do not use lifts.',
         'Gardez votre calme et éloignez-vous des fenêtres. À la plage, si la secousse est forte ou longue, gagnez tout de suite un point haut sans attendre l’alerte tsunami. N’utilisez pas les ascenseurs.',
         'Mantieni la calma e allontanati dalle finestre. In spiaggia, se la scossa è forte o lunga, raggiungi subito un punto alto senza aspettare l’allerta tsunami. Non usare gli ascensori.',
         '保持冷静，远离窗户。若在海滩感到强烈或长时间摇晃，请立即前往高处，不要等待海啸警报。请勿乘坐电梯。'),
 ciclon=P('No entres al mar. Sigue a Protección Civil, ten a la mano agua, documentos y teléfono cargado, y pregunta a tu hotel por el refugio más cercano.',
          'Stay out of the sea. Follow Civil Protection, keep water, documents and a charged phone at hand, and ask your hotel for the nearest shelter.',
          'N’entrez pas dans l’eau. Suivez la Protection civile, gardez eau, papiers et téléphone chargé, et demandez à votre hôtel l’abri le plus proche.',
          'Non entrare in mare. Segui la Protezione civile, tieni a portata acqua, documenti e telefono carico, e chiedi al tuo hotel il rifugio più vicino.',
          '不要下海。听从民防部门指示，备好饮水、证件和充满电的手机，并向酒店询问最近的避难所。'),
 mar=P('Bandera roja: no entres. Si la corriente te arrastra, no nades contra ella: flota, pide ayuda y sal en paralelo a la playa.',
       'Red flag: stay out. If a current pulls you, do not swim against it: float, call for help and swim parallel to the beach.',
       'Drapeau rouge : n’entrez pas. Si un courant vous emporte, ne luttez pas : flottez, appelez à l’aide et nagez parallèlement à la plage.',
       'Bandiera rossa: non entrare. Se la corrente ti trascina, non nuotare contro: galleggia, chiedi aiuto e nuota parallelo alla spiaggia.',
       '红旗：禁止下水。若被水流卷走，不要逆流游：先漂浮、呼救，再沿与海滩平行的方向游出。'),
 seguridad=P('Usa taxi de sitio o de aplicación y acuerda el precio antes de subir. De noche quédate en zonas con gente, lleva poco efectivo y deja el pasaporte en la caja fuerte.',
             'Use a taxi rank or an app and agree the fare before getting in. At night stay where there are people, carry little cash and leave your passport in the safe.',
             'Prenez un taxi de station ou par application et fixez le prix avant de monter. La nuit, restez dans les lieux animés, portez peu d’argent et laissez le passeport au coffre.',
             'Usa taxi di stazione o tramite app e concorda il prezzo prima di salire. Di notte resta dove c’è gente, porta pochi contanti e lascia il passaporto in cassaforte.',
             '请乘坐正规站点或应用叫车，上车前谈好价格。夜间待在人多的地方，少带现金，护照放在保险箱。'),
)

# Avisos locales con fecha de término: salen en la pantalla «Ahora».
AVISOS = [dict(hasta='2027-01-31', lugares=['caleta', 'icacos'], url='https://www.gob.mx/cofepris', n=P('Agua de mar: evita nadar en Caleta e Icacos', 'Sea water: avoid swimming at Caleta and Icacos', 'Eau de mer : évitez de nager à Caleta et Icacos', 'Acqua di mare: evita di nuotare a Caleta e Icacos', '海水提醒：请勿在卡莱塔和伊卡科斯游泳'))]
