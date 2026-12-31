# AcaTur

Guía turística de Acapulco que funciona sin conexión, en español, inglés, francés, italiano y chino. Se instala desde el navegador en teléfono, tableta o PC.

**Abrir:** https://joraort19-hub.github.io/AcaTur/

## Qué hace
- **Paseos:** itinerarios de 1 a 3 días, audioguías en 5 idiomas, pasaporte códice con insignias de plata, rutas de sabor, antes y ahora, cartelera y crucero.
- **Del puerto:** postales «Saludos desde Acapulco», sonido del puerto, oficios de «Acapulco de pie» y origen del diseño.
- **Portada viva:** la bahía cambia con la hora, el clima, el oleaje, la luna y los cruceros del día.
- **Seguridad:** semáforo de playas, refugios, ruta a terreno alto, ficha médica en el teléfono y aviso a la familia.
- **Rutas a pie sin internet**, con opción sin escaleras ni pendientes fuertes.
- **Tablero de Turismo** (`tablero.html`): qué buscan, qué no encuentran, opiniones, altas de negocios y banderas. Necesita el servidor.
- **Ahora:** clima, mar, UV, lugares cercanos y avisos de sismo y ciclón.
- **Mapa:** calles de Acapulco dentro de la app. No necesita señal.
- **Mirador:** apunta el teléfono y cada lugar aparece en su dirección real (brújula y cámara).
- **Guía:** contesta por texto o voz con la base local; con servidor, también con un modelo de lenguaje.
- **Crucero:** recorrido desde la Terminal Marítima con cuenta regresiva y alarma de calendario.
- **Útil:** frases, tipo de cambio, cámaras públicas, consejos, consulados y ajustes.
- **Emergencia:** 911, teléfonos de ayuda y tu ubicación, siempre a un toque.

## Carpetas
| Ruta | Contenido |
|---|---|
| raíz | La app ya construida (lo que publica GitHub Pages). No se edita a mano. |
| `fuente/` | Código, fichas, constructor y pruebas |
| `servidor/` | Asistente con modelo de lenguaje (opcional) |
| `docs/` | Diseño, identidad gráfica, permisos de retratos y guía de operación |

## Construir y probar
```
python3 fuente/datos/armar.py 2 2026-12-31   # arma datos.json (el número es la serie)
python3 fuente/construir.py            # firma y construye en la raíz
node --test fuente/pruebas/motores.test.mjs
python3 fuente/pruebas/bateria.py      # necesita Chrome y playwright
```
Firmar necesita la llave privada en `fuente/llaves/privada.json` o en la variable `ACATUR_LLAVE_PRIVADA`. **Nunca se sube al repositorio.**

## De dónde salen los lugares

Más de 4,600 puntos del municipio. Cada ficha dice qué tan comprobada está:

- **Confirmado en 2026:** guías, reseñas o prensa del año.
- **Dos bases independientes:** INEGI (DENUE), Overture Maps (Meta, Microsoft, Foursquare, cadenas) u OpenStreetMap coinciden en nombre, giro y sitio.
- **Directorio del INEGI:** solo esa fuente; la app pide llamar o revisar antes de ir y no lo usa en sus recomendaciones.

Créditos: INEGI, Directorio Estadístico Nacional de Unidades Económicas (noviembre de 2026); Overture Maps Foundation (CDLA-Permissive 2.0); © colaboradores de OpenStreetMap (ODbL). De Google Maps no se copia nada: solo se enlaza.

Cómo actualizar datos, usar un repositorio privado y encender el modelo de lenguaje: [`docs/OPERACION.md`](docs/OPERACION.md).

## Créditos
Mapa y servicios: © colaboradores de OpenStreetMap (ODbL), recorte de Protomaps del 30 de diciembre de 2026. Bibliotecas: MapLibre GL, PMTiles, Protomaps Basemaps (BSD-3). Letras: Ranchers, Gabarito, Instrument Sans y Noto Sans (OFL) y Yellowtail (Apache 2.0). Relieve de la portada: SRTM (NASA). Dibujos, música y texturas: originales de AcaTur (ver [`docs/IDENTIDAD.md`](docs/IDENTIDAD.md)). Clima y mar: Open-Meteo. Sismos: USGS. Ciclones: GDACS. Tipo de cambio: Frankfurter.
