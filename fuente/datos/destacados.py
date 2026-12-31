# Lugares para comer y salir confirmados en guías y prensa de 2026. hr: [días, abre, cierra] (0 = domingo). Punto: Overture/INEGI.
T = [0, 1, 2, 3, 4, 5, 6]; O = ['oleada.mx', '2026-11']; R = ['Tripadvisor', '2026-12']; P = ['El Sol de México', '2026-03']; G = ['Restaurant Guru', '2026-09']; E = ['Hoteles Emporio', '2026-05']
DEST = [ # nombre, categoría, tipo, lat, lon, horario, fuente
 ('Chile, Maíz y Frijol', 'comer', 'mexicana', 16.85685, -99.86549, [T, '08:00', '20:00'], O), ('El Jaguar', 'comer', 'pozole', 16.85499, -99.85906, [T, '08:00', '18:00'], O),
 ('Terraza Buffet', 'comer', 'mexicana', 16.8562, -99.86299, [T, '09:00', '18:00'], O), ('Yoyas', 'comer', 'cafe', 16.8477, -99.85069, None, O),
 ('El Amigo Miguel', 'comer', 'mariscos', 16.85672, -99.89342, [T, '10:00', '20:00'], O), ('Buzos Costera', 'comer', 'mariscos', 16.85569, -99.89613, [T, '11:00', '19:30'], O),
 ('El Anzuelo', 'comer', 'mariscos', 16.85368, -99.8996, [T, '10:00', '19:00'], O), ('La Cabaña de Caleta', 'comer', 'mariscos', 16.83189, -99.90321, [T, '09:00', '16:30'], O),
 ('Mariscos La Laguna Azul', 'comer', 'mariscos', 16.81502, -99.81566, [T, '10:00', '20:00'], O), ('La Finca Acapulco', 'comer', 'mexicana', 16.77882, -99.78257, [T, '08:00', '22:00'], O),
 ('7 Leguas Diamante', 'comer', 'mexicana', 16.77561, -99.77869, [T, '09:00', '18:30'], O), ('El Zorrito', 'comer', 'mexicana', 16.86133, -99.88, None, O),
 ('Mala Hierba', 'comer', 'mexicana', 16.82929, -99.8086, None, O), ('Meztizza', 'comer', 'mundo', 16.84527, -99.91119, [T, '09:00', '21:00'], O),
 ('Zibu', 'comer', 'mundo', 16.81728, -99.84401, [T, '17:00', '24:00'], O), ('Praya', 'comer', 'mundo', 16.83142, -99.8545, [T, '13:00', '23:00'], O),
 ('Cosecha', 'comer', 'mexicana', 16.84873, -99.84956, [T, '08:00', '22:00'], O), ('Restaurante Prego', 'comer', 'mundo', 16.85876, -99.87229, [T, '08:00', '22:00'], O),
 ('Chula Vista', 'comer', 'mexicana', 16.85629, -99.86636, [T, '07:00', '23:00'], O), ("Koko's", 'comer', 'mexicana', 16.84785, -99.9092, [T, '09:00', '21:00'], O),
 ('Tertulia', 'comer', 'mexicana', 16.85304, -99.84827, None, O), ('Tres Marías', 'comer', 'mariscos', 16.90254, -99.97468, None, O), ('Alejo Laguna', 'comer', 'mariscos', 16.69354, -99.64283, None, O),
 ('Flamingos Tropical Sushi', 'comer', 'mundo', 16.83802, -99.84674, [T, '14:00', '22:00'], O), ('Terra 3 Sushi Zócalo', 'comer', 'mundo', 16.84784, -99.90911, [T, '13:30', '20:00'], O),
 ('Café Wadi', 'comer', 'cafe', 16.8515, -99.90617, None, O), ('100% Natural', 'comer', 'mexicana', 16.85679, -99.86494, None, O),
 ('Paititi del Mar', 'comer', 'mariscos', 16.78735, -99.79286, None, R), ('Mario Canario', 'comer', 'mariscos', 16.77902, -99.78289, None, R), ('Las Gaviotas', 'comer', 'mariscos', 16.74463, -99.75898, None, P),
 ('La Casa de Tere', 'comer', 'pozole', 16.85037, -99.84946, None, R), ('Mariscos El Sirenito', 'comer', 'mariscos', 16.79873, -99.80765, None, G), ('Cira la Morena 1', 'comer', 'mariscos', 16.68913, -99.62811, None, G),
 ('Beto Godoy', 'comer', 'mariscos', 16.69043, -99.62329, None, G), ('Pozolería Los Güeros', 'comer', 'pozole', 16.83823, -99.8437, [[4], '', ''], R), ('Pozolería La Palmita', 'comer', 'pozole', 16.86178, -99.89988, None, G),
 ('Pozole y Tamales Licha', 'comer', 'pozole', 16.84585, -99.9087, None, G), ("Baby'O", 'noche', '', 16.84614, -99.84895, [[4, 5, 6], '23:00', ''], E), ('Palladium', 'noche', '', 16.83084, -99.85413, [[5, 6], '23:00', '05:00'], E),
]
