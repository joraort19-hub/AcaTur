# AcaTur: diseño (aprobado por el usuario el 30 de diciembre de 2026)

**Para qué.** Orientar a quien visita Acapulco, del turista local al pasajero de crucero, aun sin internet, en español, inglés, francés, italiano y chino.

**Metas.** Funcionar completa sin señal; pedir confirmación antes de actualizar; usar ubicación, brújula, cámara, voz y vibración si la persona lo permite; enlazar mapas y cámaras públicas; contestar con un guía local y, si hay servidor, con un modelo de lenguaje.
**No metas.** Reservas, pagos, cuentas de usuario, ruta paso a paso propia.
**Sería un fracaso si** inventa un dato, si se queda en blanco sin señal, si se actualiza sin permiso o si expone una llave.

## Caminos considerados
1. **Híbrido (elegido).** Guía local sin señal; modelo en la nube tras un servidor que guarda la llave. Cuesta por consulta.
2. Solo nube: mejor respuesta, pero nada sin datos móviles.
3. Solo en el teléfono: gratis, pero los modelos locales fallan en muchos teléfonos.

## Decisiones
- **Idiomas:** interfaz y fichas traducidas de antemano. No dependen del modelo.
- **Modelo:** Claude Haiku 5.5 (`claude-haiku-5-5`) detrás de `servidor/`. Apagado mientras no haya dirección en la configuración.
- **Mapa:** recorte de Protomaps/OpenStreetMap dentro de la app (4 MB), dibujado con MapLibre.
- **Datos:** paquete firmado con ECDSA P-256. La app rechaza firma inválida, huella distinta o serie que no avance.
- **Actualización:** la app y los datos se revisan por separado y se ofrecen en un solo mensaje, con novedades y peso. Nada nuevo entra en uso sin aceptar.
- **Repositorio privado:** es el taller. Una acción firma allí y publica el paquete en el repositorio público. La app nunca lleva llaves privadas.
- **En vivo:** Open-Meteo (clima y mar), USGS (sismos), GDACS (ciclones), Frankfurter (tipo de cambio). Siempre con hora de consulta.
- **Aspecto:** fondo crema, ciruela y atardecer de las paletas del proyecto; el encabezado dibuja el cielo según la altura real del sol.
- **Horarios y precios:** con fuente y fecha, y la indicación de confirmar.
