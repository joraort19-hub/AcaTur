"""Movilidad, playas, refugios, paseos y participación. Cada dato lleva fuente y fecha."""
import json, pathlib
A = pathlib.Path(__file__).parent; I = ['es', 'en', 'fr', 'it', 'zh']; P = lambda *a: dict(zip(I, a)); MOV = json.loads((A / 'movilidad.json').read_text('utf8'))
# ---- Movilidad
MOVER = dict(
 marinabus=dict(zocalo=['07:00', '09:30', '12:45', '15:15'], marques=['08:15', '11:00', '14:00', '16:30'], dura=55, p=[30, 60, 160], f=['Food and Pleasure y prensa', '2026-07']),
 camion=dict(p=15, f=['Comisión Técnica de Transporte, vía UnoTV', '2026']), rutas_camion=['Base–Caleta', 'Rena–Base', 'Zapata–Costera', 'Hospital–Ygriega–Centro', 'Vacacional–Centro'],
 acabus=dict(p=15, f=['El Sur', '2026-12-05'], rutas=[['RT1', 'Renacimiento', 'Zócalo'], ['RT2', 'Retorno', 'Zócalo'], ['RT3', 'Coloso', 'Zócalo'], ['RT4', 'Base Naval / La Ceiba', 'Zócalo'], ['RT5', 'Renacimiento', 'Base Naval']]),
 taxi=dict(f=['Taxi en Acapulco y México Ruta Mágica', '2026'], l=[
  [P('Costera ↔ Zócalo', 'Costera ↔ Zócalo', 'Costera ↔ Zócalo', 'Costera ↔ Zócalo', '海滨大道 ↔ 索卡洛'), 80, 100],
  [P('Aeropuerto → Diamante', 'Airport → Diamante', 'Aéroport → Diamante', 'Aeroporto → Diamante', '机场 → 钻石区'), 400, 550],
  [P('Aeropuerto → Costera', 'Airport → Costera', 'Aéroport → Costera', 'Aeroporto → Costera', '机场 → 海滨大道'), 650, 850],
  [P('Aeropuerto → Zócalo, Caleta o La Quebrada', 'Airport → Zócalo, Caleta or La Quebrada', 'Aéroport → Zócalo, Caleta ou La Quebrada', 'Aeroporto → Zócalo, Caleta o La Quebrada', '机场 → 索卡洛、卡莱塔或拉克夫拉达'), 800, 800],
  [P('Aeropuerto → Pie de la Cuesta', 'Airport → Pie de la Cuesta', 'Aéroport → Pie de la Cuesta', 'Aeroporto → Pie de la Cuesta', '机场 → 皮耶德拉奎斯塔'), 900, 1200]]))
# ---- Playas: último dictamen de Cofepris (muestreo 23-nov a 2-dic de 2026) y cuánto entra el oleaje del mar abierto (0 a 1; criterio de AcaTur por orientación)
PLAYAS = dict(f=['Cofepris, invierno 2026', '2026-12-18'], vence='2027-04-01', l=[
 ['caleta', 0, .2], ['caletilla', 1, .2], ['roqueta', 1, .2], ['tlacopanocha', 1, .15], ['angosta', None, .8], ['hornos', 1, .45], ['morro', 1, .6], ['condesa', 1, .75], ['icacos', 0, .5], ['puerto-marques', 1, .2], ['majahua', 1, .2], ['revolcadero', 1, 1], ['pie-cuesta', 1, 1], ['barra-vieja', None, 1]])
# ---- Refugios temporales 2026, Protección Civil de Guerrero
NOM = '''Primaria Guadalupe Victoria|Primaria Luis Donaldo Colosio|Primaria Plan de Ayutla|Secundaria Federal 3 Aztecalli|Centro de Estudios Tecnológicos del Mar|CETIS 41|Secundaria Federal 4|Secundaria 2 Jesús Mastache Román|Jardín de Niños Educadora Guerrerense|Secundaria Técnica 1 Juan de Dios Bátiz|Secundaria Federal Amado Nervo|Secundaria Ignacio Chávez|DIF Margarita Maza de Juárez|Colegio de Bachilleres 2|Primaria María Orozco de Marrón|Primaria Netzahualcóyotl|Primaria José Guadalupe Zuno|Primaria Juan Escutia|Primaria Plan de Ayala|Templo El Buen Pastor|Colegio de Bachilleres 16|Secundaria David Alfaro Siqueiros|Templo Rosa de Sharón|Unidad Deportiva Jorge Campos|CETIS 90|Jardín de Niños Vasco de Quiroga|Primaria Juan Álvarez|Primaria Artículo 123|Primaria Francisco Figueroa Mata|Secundaria Técnica 152|Unidad Académica, Llano Largo|Primaria Felícitas V. Jiménez|Secundaria Juan N. Álvarez|Primaria Emiliano Zapata'''.split('|')
assert len(NOM) == len(MOV['refugios']) == 34
REFUGIOS = dict(f=['Protección Civil de Guerrero, Catálogo de Refugios Temporales', '2026-05'], l=[[n, r['lat'], r['lon'], r['cap']] for n, r in zip(NOM, MOV['refugios'])])
# ---- Pasaporte Bahía Histórica (lista de Fonatur, 28-dic-2026). [id, nombre, lat, lon, radio]
S = lambda i, la, lo, r, *n: dict(id=i, lat=la, lon=lo, r=r, n=P(*(n if len(n) == 5 else n * 5)))
PASAPORTE = [S('marinabus', 16.84785, -99.90755, 120, 'Marinabús', 'Marinabús ferry', 'Marinabús', 'Marinabús', '海上巴士'), S('malecon', 16.84798, -99.90772, 150, 'Malecón', 'Waterfront', 'Front de mer', 'Lungomare', '海滨步道'),
 S('jardin-puerto', 16.8490, -99.9048, 250, 'Jardín del Puerto', 'Port Garden', 'Jardin du port', 'Giardino del porto', '港口花园'), S('fuerte', 16.85023, -99.9037, 150, 'Fuerte de San Diego', 'San Diego Fort', 'Fort de San Diego', 'Forte di San Diego', '圣地亚哥堡'),
 S('museo-regiones', 16.84985, -99.90392, 100, 'Museo de las Ocho Regiones', 'Museum of the Eight Regions', 'Musée des huit régions', 'Museo delle Otto Regioni', '八大区博物馆'), S('museo-mascara', 16.84956, -99.9047, 100, 'Museo de la Máscara', 'Mask Museum', 'Musée du masque', 'Museo della Maschera', '面具博物馆'),
 S('museo-naval', 16.84955, -99.90483, 100, 'Museo Histórico Naval', 'Naval History Museum', 'Musée naval', 'Museo navale', '海军历史博物馆'), S('oviedo', 16.8491, -99.90746, 100, 'Edificio Oviedo', 'Oviedo Building', 'Édifice Oviedo', 'Edificio Oviedo', '奥维多大楼'),
 S('zocalo', 16.84869, -99.90851, 120, 'Zócalo', 'Zócalo', 'Zócalo', 'Zócalo', '索卡洛广场'), S('catedral', 16.84915, -99.90872, 100, 'Catedral', 'Cathedral', 'Cathédrale', 'Cattedrale', '大教堂'),
 S('bassi', 16.8499, -99.9089, 100, 'Murales de Sofía Bassi', 'Sofía Bassi murals', 'Fresques de Sofía Bassi', 'Murales di Sofía Bassi', '索菲亚·巴西壁画'), S('mision', 16.84764, -99.90968, 100, 'Hotel Misión', 'Hotel Misión', 'Hôtel Misión', 'Hotel Misión', '米西翁酒店'),
 S('galeon', 16.84739, -99.90849, 200, 'El Galeón de Manila', 'The Manila Galleon', 'Le galion de Manille', 'Il Galeone di Manila', '马尼拉大帆船'), S('mirador', 16.84653, -99.91451, 120, 'Hotel El Mirador', 'Hotel El Mirador', 'Hôtel El Mirador', 'Hotel El Mirador', '观景酒店'),
 S('quebrada', 16.84576, -99.91476, 150, 'La Quebrada', 'La Quebrada', 'La Quebrada', 'La Quebrada', '拉克夫拉达')]
# ---- Agenda. [desde, hasta, hora, lugar, título, fuente, liga]
MI = 'https://entretenimiento.mundoimperial.com/'
EVENTOS = [
 ['2026-12-29', '2027-01-01', '12:00', 'icacos', P('Arena Fest, playa Icacos', 'Arena Fest, Icacos beach', 'Arena Fest, plage Icacos', 'Arena Fest, spiaggia Icacos', 'Arena Fest 伊卡科斯海滩'), 'Periódico Palacio', ''],
 ['2027-01-02', '', '19:00', 'arena-gnp', P(*['Lucha Libre AAA'] * 5), 'Mundo Imperial', MI], ['2027-01-16', '', '', 'forum', P(*['Una Eva y Tres Galanes'] * 5), 'Mundo Imperial', MI],
 ['2027-01-23', '', '21:00', 'arena-gnp', P(*['Remmy Valenzuela'] * 5), 'Mundo Imperial y Bandsintown', MI], ['2027-02-13', '', '21:00', 'forum', P(*['Espinoza Paz'] * 5), 'Mundo Imperial', MI],
 ['2027-02-20', '2027-02-27', '', 'arena-gnp', P('Abierto Mexicano de Tenis 2027', 'Mexican Open tennis 2027', 'Open du Mexique de tennis 2027', 'Open messicano di tennis 2027', '2027墨西哥网球公开赛'), 'Claro Sports y Publimetro', 'https://abiertomexicanodetenis.com/'],
 ['2027-03-15', '', '18:30', 'forum', P(*['31 Minutos'] * 5), 'Bandsintown', ''], ['2027-03-26', '', '21:00', 'arena-gnp', P(*['Edén Muñoz'] * 5), 'Mundo Imperial y Bandsintown', MI], ['2027-04-24', '', '', 'forum', P(*['Siddhartha'] * 5), 'Mundo Imperial', MI]]
# ---- Rutas de sabor
R = lambda i, dia, l, n, d: dict(id=i, dia=dia, l=l, n=P(*n), d=P(*d))
SABORES = [
 R('pozole', 4, ['pozoleria-los-gueros', 'el-jaguar', 'la-casa-de-tere', 'pozole-y-tamales-licha', 'pozoleria-la-palmita', 'pozolito-show'], ('Jueves de pozole', 'Pozole Thursday', 'Jeudi du pozole', 'Giovedì del pozole', '星期四玉米浓汤之路'),
   ('En Guerrero el jueves se come pozole. Pide el verde, con aguacate, chicharrón y orégano. Varias casas ponen música.', 'In Guerrero, Thursday is pozole day. Order the green one, with avocado, pork crackling and oregano. Several places have live music.', 'Dans le Guerrero, le jeudi est le jour du pozole. Demandez le vert, avec avocat, couenne croustillante et origan. Plusieurs maisons ont de la musique.', 'Nel Guerrero il giovedì si mangia pozole. Ordina quello verde, con avocado, ciccioli e origano. In vari locali c’è musica.', '在格雷罗，星期四要吃玉米浓汤。推荐绿色口味，配牛油果、炸猪皮和牛至，有些店还有音乐。')),
 R('talla', None, ['cira-la-morena-1', 'beto-godoy', 'alejo-laguna'], ('Pescado a la talla en Barra Vieja', 'Fish a la talla in Barra Vieja', 'Poisson a la talla à Barra Vieja', 'Pesce a la talla a Barra Vieja', '巴拉别哈炭烤鱼'),
   ('Pescado abierto, untado con chile y asado a la leña, frente al mar abierto. Está lejos: calcula una hora desde la Costera. No es playa para nadar.', 'Fish opened, rubbed with chilli and grilled over wood, facing the open sea. It is far: allow an hour from the Costera. Not a swimming beach.', 'Poisson ouvert, enduit de piment et grillé au bois, face à l’océan. C’est loin : comptez une heure depuis la Costera. On ne s’y baigne pas.', 'Pesce aperto, spalmato di peperoncino e cotto a legna, davanti al mare aperto. È lontano: calcola un’ora dalla Costera. Non è una spiaggia per nuotare.', '整鱼剖开、抹辣椒酱、柴火慢烤，面对大洋。路程较远，从海滨大道出发约一小时，不适合游泳。')),
 R('mar', None, ['el-amigo-miguel', 'buzos-costera', 'el-anzuelo', 'la-cabana-de-caleta'], ('Mariscos del puerto', 'Seafood in the old port', 'Fruits de mer du vieux port', 'Pesce del porto', '老港海鲜之路'),
   ('Cocteles, ceviche y pescado frito entre Hornos y Caleta. Mejor al mediodía: varios cierran antes de que anochezca.', 'Seafood cocktails, ceviche and fried fish between Hornos and Caleta. Best at midday: several close before dark.', 'Cocktails de fruits de mer, ceviche et poisson frit entre Hornos et Caleta. À midi de préférence : plusieurs ferment avant la nuit.', 'Cocktail di mare, ceviche e pesce fritto tra Hornos e Caleta. Meglio a mezzogiorno: molti chiudono prima di sera.', '从奥尔诺斯到卡莱塔，品尝海鲜杯、酸橘汁腌鱼和炸鱼。建议中午前往，有些店天黑前打烊。')),
 R('desayuno', None, ['chile-maiz-y-frijol', 'koko-s', 'chula-vista', 'cafe-wadi'], ('Desayuno costeño', 'Breakfast by the coast', 'Petit déjeuner sur la côte', 'Colazione costiera', '海岸早餐之路'),
   ('Huevos, chilaquiles, fruta y café de la sierra de Guerrero, del Zócalo a Condesa.', 'Eggs, chilaquiles, fruit and coffee from the Guerrero mountains, from the Zócalo to Condesa.', 'Œufs, chilaquiles, fruits et café des montagnes du Guerrero, du Zócalo à Condesa.', 'Uova, chilaquiles, frutta e caffè delle montagne del Guerrero, dallo Zócalo a Condesa.', '从索卡洛到孔德萨，品尝鸡蛋、辣酱玉米片、水果和格雷罗山区咖啡。'))]
# ---- Antes y ahora. Obras de dominio público y fotografías con licencia libre
ANTES = [
 dict(id='bahia', lugar='capilla-paz', a='fotos/bahia-1628.webp', b='fotos/bahia-2004.webp', y=['1628', '2004'], n=P('La bahía', 'The bay', 'La baie', 'La baia', '海湾'), d=P('En 1628, unas cuantas casas, el fuerte y los galeones. El dibujo es de Adrián Boot, el ingeniero del Fuerte de San Diego. La ciudad de hoy cubre toda la orilla.', 'In 1628 there were a few houses, the fort and the galleons. The view is by Adrian Boot, the engineer of San Diego Fort. Today the city covers the whole shore.', 'En 1628, quelques maisons, le fort et les galions. La vue est d’Adrian Boot, l’ingénieur du fort de San Diego. Aujourd’hui, la ville couvre tout le rivage.', 'Nel 1628 poche case, il forte e i galeoni. La veduta è di Adrian Boot, l’ingegnere del Forte di San Diego. Oggi la città copre tutta la riva.', '1628年，这里只有几座房屋、堡垒和大帆船。作者是圣地亚哥堡的工程师阿德里安·博特。如今城市已遍布整条海岸。'),
      c='1628: Adrián Boot, dominio público. 2004: Nam from D-Block, CC BY 2.0, Wikimedia Commons.'),
 dict(id='quebrada', lugar='quebrada', a='fotos/quebrada-2007.webp', b='', y=['2007', ''], n=P('La Quebrada', 'La Quebrada', 'La Quebrada', 'La Quebrada', '拉克夫拉达'), d=P('Un clavadista en el aire, con la bandera al fondo, en 2007. Párate en el mismo mirador, toma tu foto y compárala.', 'A diver in mid-air with the flag behind him, in 2007. Stand at the same viewpoint, take your photo and compare.', 'Un plongeur en plein vol, le drapeau derrière lui, en 2007. Placez-vous au même belvédère, prenez votre photo et comparez.', 'Un tuffatore in volo con la bandiera sullo sfondo, nel 2007. Mettiti nello stesso belvedere, scatta la tua foto e confrontala.', '2007年，跳水者凌空一跃，身后是国旗。请站在同一观景台拍照并对比。'),
      c='2007: Álvaro de la Paz Franco, CC0, Wikimedia Commons.')]
# ---- Glosario de menús: [palabra en la carta, es, en, fr, it, zh]
MENU = [x.split('|') for x in '''pozole|caldo de maíz con carne y hierbas|maize and meat soup with herbs|soupe de maïs à la viande|zuppa di mais con carne|玉米肉汤
pescado a la talla|pescado abierto con chile, a las brasas|butterflied fish with chilli, chargrilled|poisson ouvert au piment, grillé|pesce aperto al peperoncino, alla brace|炭烤辣酱开背鱼
ceviche|pescado crudo curado en limón|raw fish cured in lime|poisson cru mariné au citron vert|pesce crudo marinato nel lime|青柠腌生鱼
aguachile|camarón crudo con limón y chile, muy picante|raw prawns in lime and chilli, very spicy|crevettes crues au citron et piment, très épicé|gamberi crudi con lime e peperoncino, molto piccante|青柠辣椒生虾，很辣
tiritas|tiras de pescado crudo con limón y cebolla|raw fish strips with lime and onion|lamelles de poisson cru, citron et oignon|striscioline di pesce crudo con lime e cipolla|青柠洋葱生鱼条
coctel de camarón|camarón frío en salsa de jitomate|cold prawns in tomato sauce|crevettes froides en sauce tomate|gamberi freddi in salsa di pomodoro|冷虾番茄杯
ostiones|ostras|oysters|huîtres|ostriche|牡蛎
pulpo|pulpo|octopus|poulpe|polpo|章鱼
camarones a la diabla|camarones en salsa muy picante|prawns in very spicy sauce|crevettes en sauce très épicée|gamberi in salsa molto piccante|魔鬼辣酱虾
al mojo de ajo|con ajo dorado y mantequilla|with golden garlic and butter|à l’ail doré et au beurre|con aglio dorato e burro|蒜香黄油
huachinango|pargo rojo|red snapper|vivaneau rouge|dentice rosso|红鲷鱼
mojarra frita|pescado entero frito|whole fried fish|poisson entier frit|pesce intero fritto|整条炸鱼
sopa de mariscos|caldo con pescado, camarón y almeja|soup with fish, prawns and clams|soupe de poisson, crevettes et palourdes|zuppa di pesce, gamberi e vongole|海鲜汤
relleno de cuche|cerdo horneado con fruta y chile|oven-baked pork with fruit and chilli|porc au four aux fruits et piment|maiale al forno con frutta e peperoncino|水果辣椒烤猪肉
bolillo|pan blanco|white bread roll|petit pain blanc|panino bianco|白面包
tacos al pastor|tacos de cerdo adobado con piña|marinated pork tacos with pineapple|tacos de porc mariné à l’ananas|tacos di maiale marinato con ananas|菠萝腌猪肉塔可
barbacoa|carne cocida lentamente al vapor|slow-steamed meat|viande cuite lentement à la vapeur|carne cotta lentamente al vapore|慢蒸肉
birria|carne en caldo de chile, de chivo o res|goat or beef in chilli broth|chèvre ou bœuf au bouillon pimenté|capra o manzo in brodo piccante|辣汤炖羊肉或牛肉
carnitas|cerdo cocido en su grasa|pork cooked in its own fat|porc confit|maiale cotto nel suo grasso|慢炸猪肉
chicharrón|piel de cerdo frita|fried pork skin|couenne de porc frite|cotenna di maiale fritta|炸猪皮
tamal|masa de maíz rellena, al vapor|steamed filled maize dough|pâte de maïs farcie à la vapeur|impasto di mais ripieno al vapore|玉米粽子
quesadilla|tortilla doblada con queso|folded tortilla with cheese|tortilla pliée au fromage|tortilla piegata con formaggio|奶酪玉米饼
picadas|tortilla gruesa con salsa y queso|thick tortilla with salsa and cheese|galette épaisse avec sauce et fromage|tortilla spessa con salsa e formaggio|厚玉米饼配辣酱奶酪
chilaquiles|totopos con salsa, crema y queso|tortilla chips in salsa with cream and cheese|chips de maïs en sauce, crème et fromage|triangoli di mais in salsa, panna e formaggio|辣酱玉米片
enchiladas|tortillas rellenas bañadas en salsa|filled tortillas covered in sauce|tortillas farcies nappées de sauce|tortillas ripiene ricoperte di salsa|酱汁玉米卷
mole|salsa espesa de chiles, especias y a veces cacahuate|thick sauce of chillies, spices and sometimes peanuts|sauce épaisse aux piments, épices et parfois cacahuètes|salsa densa di peperoncini, spezie e a volte arachidi|辣椒香料浓酱，可能含花生
frijoles|frijoles|beans|haricots|fagioli|豆子
arroz|arroz|rice|riz|riso|米饭
aguacate|aguacate|avocado|avocat|avocado|牛油果
nopales|cactus tierno|tender cactus|jeune cactus|cactus tenero|仙人掌
salsa verde|salsa de tomate verde y chile|green tomatillo and chilli sauce|sauce verte au piment|salsa verde piccante|绿辣酱
a la plancha|cocido en plancha con poco aceite|griddled with little oil|cuit à la plancha|cotto alla piastra|铁板煎
empanizado|cubierto de pan y frito|breaded and fried|pané et frit|impanato e fritto|裹面包糠炸
agua de jamaica|bebida fría de flor de hibisco|cold hibiscus drink|boisson froide à l’hibiscus|bevanda fredda all’ibisco|洛神花冷饮
agua de horchata|bebida fría de arroz y canela|cold rice and cinnamon drink|boisson froide au riz et à la cannelle|bevanda fredda di riso e cannella|米浆肉桂冷饮
coco frío|agua de coco en su cáscara|coconut water in the shell|eau de coco dans sa coque|acqua di cocco nel guscio|冰椰子
mezcal|destilado de agave|agave spirit|alcool d’agave|distillato di agave|龙舌兰烈酒
cacahuate|cacahuate|peanut|cacahuète|arachidi|花生
propina|propina|tip|pourboire|mancia|小费'''.split('\n')]
assert all(len(x) == 6 for x in MENU)
MAS = dict(mover=MOVER, playas=PLAYAS, refugios=REFUGIOS, pasaporte=PASAPORTE, eventos=EVENTOS, sabores=SABORES, antes=ANTES, menu=MENU)
# ---- Servicios de paso: baños, estacionamientos, accesos a playa
def servicios():
    for s in MOV['serv']:
        n = s['n'].title().replace('Sin Nombre', '').strip() if s['t'] == 'x' else ''
        yield dict(cat='bano' if s['t'] == 'bano' else 'estaciona', lat=s['lat'], lon=s['lon'], n='Baños públicos' if s['t'] == 'bano' else 'Estacionamiento', osm=1, v=1, x='D')
    for s in MOV['accesos']: yield dict(cat='acceso', lat=s['lat'], lon=s['lon'], n='Acceso a ' + (s['n'].replace('Playa', 'playa') or 'playa'), osm=1, v=2, x='O')
# Accesibles según OpenStreetMap o su propia descripción oficial. (lat, lon, radio, nombre que debe contener)
ACCESIBLES = [('Toks', 16.85126, -99.85401), ('Toks', 16.85903, -99.89417), ('Toks', 16.79756, -99.81353), ('Krystal', 16.86004, -99.88385), ('Amares', 16.85546, -99.86108), ('Baños', 16.85729, -99.8916), ('Baños', 16.76716, -99.78702), ('Baños', 16.78086, -99.79367), ('Baños', 16.783, -99.79173)]
