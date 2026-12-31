# Identidad gráfica de AcaTur

Meta: que Acapulco se vea grande y atractivo otra vez. Un motivo por lugar, para que no compitan entre sí.

## Colores
| Nombre | Claro | Oscuro | Uso |
|---|---|---|---|
| Mar de La Roqueta | `#0B5E73` | `#74CDDC` | Botones principales, trazo de la bahía |
| Bugambilia | `#B0195E` | `#FF92C4` | Marca, títulos, lugar activo |
| Atardecer de Pie de la Cuesta | `#F2803A` | `#F58B48` | Tejidos y acentos; nunca texto sobre arena |
| Pozole verde | `#46702A` | `#A8D67C` | Confirmado, en línea, naturaleza |
| Arena / La Quebrada de noche | `#FFF1DC` | `#0E1C2E` | Fondo |
| Rojo de emergencia | `#C02A2F` | `#D23A3F` | Solo emergencias |

Los textos cumplen contraste de 4.5 a 1 o más.

## Letras
Ranchers para títulos y carteles, Yellowtail para el lema y las postales, Gabarito para subtítulos, Instrument Sans para leer. En chino se usa la letra del teléfono.

## Dónde vive cada motivo
| Motivo | Lugar en la app | Archivo |
|---|---|---|
| Clavadista (la A) | Marca, íconos, sellos | `fuente/js/11_arte.js` (`LINEA`) |
| Curva real de la bahía | Encabezados, botones, ficha con tu punto | `GEO`, de OpenStreetMap |
| Bahía viva | Portada | `Z.escena`; cerros de SRTM; edificios ilustrativos |
| Máscaras | Mapa (Maravilla), Guía (tigre), Paseos (diablo), Útil (tlacololero) | `MASCARA` |
| Papel amate | Pasaporte | `arte/amate.webp`, `GLIFO` |
| Plata | Insignias | `MOTIVO` |
| Laca | Marco de fotos | `arte/laca.svg` |
| Mosaico y concha | Franja del mar, reloj del crucero | `arte/mosaico.webp`, `arte/conchas.svg` |
| Silla Acapulco | Separadores y tarjetas | `arte/silla*.svg` |
| Carteles de cine | Agenda y noche | `CARTEL` |
| Postales | Ficha de cada lugar | `fuente/js/15_puerto.js` |
| Sonido | Paseos, Sonido del puerto | `fuente/herramientas/sonidos.py` |

Texturas y marcos se regeneran con `python3 fuente/herramientas/arte.py`; íconos de instalación con `iconos.py`.

## Respeto a las obras y a los oficios
- Todos los dibujos son originales. No se copió ninguna pieza ni fotografía.
- «Lacas de Olinalá» tiene denominación de origen (DOF, 22 de julio de 2022). La app dice «homenaje a Olinalá» y nunca presenta el marco como laca de Olinalá.
- El mosaico evoca los materiales del mural de la Casa de los Vientos, de Diego Rivera, sin copiar sus figuras.
- Las máscaras representan tipos tradicionales de las danzas, sin ridiculizarlas. Antes de una campaña oficial conviene que las revisen danzantes de Guerrero.
- Lo ideal es encargar versiones propias a artesanos de Olinalá, Taxco, Xalitla y Ameyaltepec, con pago y crédito.
