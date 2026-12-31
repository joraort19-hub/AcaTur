# Operar AcaTur

## Renovar la base de negocios

`cd fuente/datos && pip install duckdb && python3 recolectar.py /ruta/de/trabajo AAAA-MM-DD.0` descarga el DENUE del INEGI, Overture (la fecha es la de su última edición) y OpenStreetMap, los cruza y escribe `servicios.json`. Usa una carpeta de trabajo vacía para forzar la descarga. Después, `armar.py`. Los confirmados a mano están en `destacados.py`; los avisos con fecha de término, en `utiles.py` (`AVISOS`). Si Cofepris levanta el aviso de Caleta e Icacos, quita `agua=AGUA` en `fichas.py` y vacía `AVISOS`.

## Renovación mensual con tu aprobación

El día 3 de cada mes, `.github/workflows/renovar.yml` cruza las bases, corre las pruebas y abre una propuesta (Pull request) con lo que entra y lo que sale. Nada cambia hasta que la aceptas con **Merge**; entonces `publicar.yml` firma y publica. Si desaparecen fichas o confirmados, el título empieza con «ALTO».

Se prepara una sola vez, en GitHub, *Settings* del repositorio:

1. *Actions → General → Workflow permissions*: marca «Allow GitHub Actions to create and approve pull requests».
2. *Secrets and variables → Actions → New repository secret*: nombre `ACATUR_LLAVE_PRIVADA`, valor el contenido completo de `AcaTur-llave-privada.json`.

Para probarla sin esperar: pestaña *Actions → Renovar base de lugares → Run workflow*.

## Verificar lugares en persona

Abre `https://joraort19-hub.github.io/AcaTur/#verificar` en el teléfono, estando en la calle. Muestra lo que hay a menos de 150 m; marca abierto, cerrado o dato mal, y descarga `verificados.json`. Ponlo en `fuente/datos/` y publica: los abiertos salen con el sello y la fecha. Los cerrados se quitan a mano de `servicios.json`.

## Encender el servidor

Sin servidor, la app funciona completa sin internet. Con él se encienden: el modelo de lenguaje, el traductor de menús por foto, el reconocimiento por foto, la ubicación en vivo para la familia, las altas de negocios, las opiniones y el tablero. Elige una de las dos:

**Cloudflare Workers** (sin máquina propia). Necesitas una cuenta tuya de Cloudflare y otra de la consola de Claude.

1. `cd servidor && npx wrangler login`
2. `npx wrangler d1 create acatur` y copia el `database_id` en `wrangler.toml`
3. `npx wrangler secret put ANTHROPIC_API_KEY` y `npx wrangler secret put CLAVE_TABLERO` (16 caracteres o más, inventada por ti)
4. `npx wrangler deploy`: te da una dirección `https://acatur.TU-CUENTA.workers.dev`

**Servidor propio** (Node 22.13 o más reciente, detrás de nginx o Caddy con HTTPS). Copia `ejemplo.variables` a un `.env` fuera del repositorio, llénalo y corre `node --env-file=/ruta/.env servidor.mjs`.

Después, en ambos casos: pon la dirección en `asistente: ''` de `fuente/js/00_config.js`, sube `version`, construye y publica. El tablero queda en `https://joraort19-hub.github.io/AcaTur/tablero.html`.

Pon un límite de gasto mensual en la consola de Claude. Los topes propios están en `TOPE_DIARIO` y `TOPE_FOTOS`.

## Qué guarda el servidor

- Opiniones: día, idioma y texto, sin correos ni teléfonos. Sin nombre, sin IP.
- Búsquedas: palabra, idioma, día y cuántas veces, solo de quien lo activó. El tablero enseña una palabra a partir de tres repeticiones.
- Ubicación en vivo: cifrada en el teléfono; la llave va en la liga y el servidor no puede leerla. Se borra a las 6 horas o al dejar de compartir.
- Fotos y preguntas: se envían al modelo y no se guardan.

## Audioguías

Los guiones están en `fuente/datos/guiones.py`. Para grabarlas: descarga `kokoro-v1.0.onnx` y `voices-v1.0.bin` del proyecto kokoro-onnx, `pip install kokoro-onnx soundfile misaki pypinyin jieba cn2an ordered-set` y `python3 fuente/herramientas/voces.py CARPETA`. Solo vuelve a grabar lo que cambió.

## Encender el mapa de Google

1. En Google Cloud crea un proyecto, activa **Maps Embed API** y crea una llave.
2. Restríngela al sitio `https://joraort19-hub.github.io/*` y solo a Maps Embed API: la llave es visible en la app, y esa restricción es lo que la protege.
3. Ponla en `google: ''` de `fuente/js/00_config.js`, sube `version`, construye y publica.

## 1. Cambiar un lugar, un horario o un teléfono
1. Edita `fuente/datos/fichas.py` (lugares) o `fuente/datos/utiles.py` (frases, teléfonos, cruceros). Cada texto lleva los cinco idiomas en el orden español, inglés, francés, italiano, chino.
2. Escribe qué cambió en `fuente/datos/novedades.json`. Es lo que verá la gente en el mensaje.
3. `cd fuente/datos && python3 armar.py 3 2027-01-31` (serie y fecha) (sube el número en cada publicación; la app solo acepta series mayores).
4. `python3 fuente/construir.py` y sube los cambios a `main`.

Cada teléfono, al abrir la app con señal, muestra el mensaje con novedades y peso, y actualiza solo si la persona acepta.

## 2. Cambiar la aplicación
Igual, pero sube además `version` en `fuente/js/00_config.js` y edita `fuente/novedades-app.json`. Solo se descargan los archivos que cambiaron.

## 3. Trabajar desde un repositorio privado
La app no puede leer un repositorio privado sin llevar dentro una llave que cualquiera podría sacar. Por eso el privado es el taller y publica en el público:
1. Crea un repositorio privado, por ejemplo `AcaTur-taller`, con una copia de este.
2. En sus *Secrets and variables → Actions* guarda `ACATUR_LLAVE_PRIVADA` (contenido de `privada.json`) y `ACATUR_PUBLICAR` (un token de acceso con permiso de escritura solo sobre `AcaTur`).
3. Copia `docs/publicar.yml` a `.github/workflows/publicar.yml` del privado.
4. En *Actions → Publicar AcaTur → Run workflow* se prueba, se firma y se publica.

Si la llave privada se pierde o se filtra: `node fuente/herramientas/firmar.mjs llaves` (borra antes la carpeta `llaves`), copia `llaves/publica.json` a `fuente/publica.json` y publica una versión nueva de la aplicación.

## 4. Modelo de lenguaje
Modelo propuesto: **Claude Haiku 5.5** (`claude-haiku-5-5`). Se enciende con el servidor completo: sigue «Encender el servidor», arriba. Límites: 8 preguntas por minuto y 60 por día por persona, 20 fotos por día por persona, y los topes totales de `TOPE_DIARIO` y `TOPE_FOTOS`. No guarda conversaciones. Si falla, contesta el guía sin conexión.

## 5. Antes de usarla como app oficial
- Validar con Turismo municipal y CAPTA los teléfonos, horarios, costos y lugares.
- Pedir autorización para usar escudo o nombre del Ayuntamiento, y publicar el aviso de privacidad.
- Open-Meteo es gratuito para uso no comercial y con tope de consultas: revisar sus condiciones para uso oficial o masivo.
