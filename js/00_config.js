// Lo único que hay que tocar para configurar AcaTur.
globalThis.AT = globalThis.AT || {};
AT.CONFIG = {
  version: '1.3.0',
  // Dirección del servidor (carpeta servidor/). Vacía = sin modelo, traductor de fotos, altas en línea, ubicación en vivo ni tablero.
  asistente: '',
  // Llave de Google Maps Embed API (opcional). Con ella, cada ficha muestra el mapa de Google cuando hay señal. Restríngela a tu dominio en Google Cloud.
  google: '',
  // Paquete de datos firmado. Puede apuntar a otro sitio público, p. ej. raw.githubusercontent.com/...
  datos: 'datos/',
  // Llave PÚBLICA con la que se comprueba la firma. La privada nunca va aquí.
  llave: {"kty": "EC", "crv": "P-256", "x": "qSw11gKtyDpWW-6q5lmLdBLWBYnFgvFH-60lmvgED-E", "y": "pPq3e-zKjGeCSw7sDc8V68PdNfTDoUJTi1ebRfRiegg"},
  sitio: 'https://joraort19-hub.github.io/AcaTur/',
  repositorio: 'https://github.com/joraort19-hub/AcaTur',
};
AT.IDIOMAS = { es: 'Español', en: 'English', fr: 'Français', it: 'Italiano', zh: '中文' };
AT.LOCAL = { es: 'es-MX', en: 'en-US', fr: 'fr-FR', it: 'it-IT', zh: 'zh-CN' };
