# Operar AcaTur

## Renovar la base de negocios

`cd fuente/datos && pip install duckdb && python3 recolectar.py /ruta/de/trabajo AAAA-MM-DD.0` descarga el DENUE del INEGI, Overture (la fecha es la de su última edición) y OpenStreetMap, los cruza y escribe `servicios.json`. Usa una carpeta de trabajo vacía para forzar la descarga. Después, `armar.py`. Los confirmados a mano están en `destacados.py`; los avisos con fecha de término, en `utiles.py` (`AVISOS`). Si Cofepris levanta el aviso de Caleta e Icacos, quita `agua=AGUA` en `fichas.py` y vacía `AVISOS`.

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

## 4. Encender el modelo de lenguaje
Modelo propuesto: **Claude Haiku 5.5** (`claude-haiku-5-5`).
1. Crea una llave en https://platform.claude.com y ponle un límite de gasto mensual.
2. Elige dónde corre `servidor/asistente.mjs`:
   - **Servidor propio:** Node 20 o posterior, variables de `servidor/ejemplo.variables`, y HTTPS con un proxy (Caddy o nginx; entonces `TRAS_PROXY=1`). `node servidor/asistente.mjs`.
   - **Cloudflare Workers:** el archivo ya exporta `fetch`; las mismas variables, con la llave como *secret*. Los límites viven en memoria: añade una regla de *rate limiting* en Cloudflare.
3. Escribe su dirección HTTPS en `asistente` de `fuente/js/00_config.js`, sube la versión, construye y publica.

El servidor solo acepta la dirección de la app, limita a 8 preguntas por minuto y 60 por día por persona, y a `TOPE_DIARIO` en total. No guarda conversaciones. Si falla, contesta el guía local.

## 5. Antes de usarla como app oficial
- Validar con Turismo municipal y CAPTA los teléfonos, horarios, costos y lugares.
- Pedir autorización para usar escudo o nombre del Ayuntamiento, y publicar el aviso de privacidad.
- Open-Meteo es gratuito para uso no comercial y con tope de consultas: revisar sus condiciones para uso oficial o masivo.
