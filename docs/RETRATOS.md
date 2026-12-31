# Acapulco de pie: sumar a una persona real

Hoy la sección muestra dibujos de oficios. Para agregar a una persona real:

1. Explícale dónde saldrá, en qué idiomas y que puede pedir que se quite cuando quiera.
2. Pide su permiso por escrito con el texto de abajo. Guárdalo fuera de este repositorio, que es público.
3. Agrega la foto o ilustración a `fuente/fotos/` (vertical, 900 × 1200, webp) y un registro a `fuente/datos/retratos.json`:

```json
[{"nombre": "Nombre como quiere aparecer", "foto": "fotos/retrato-ejemplo.webp", "permiso": "2027-01-15",
  "d": {"es": "…", "en": "…", "fr": "…", "it": "…", "zh": "…"}}]
```

4. Arma los datos con una serie nueva y construye la app. Sin fecha de permiso, `armar.py` se detiene. La fecha no se publica.

## Texto de permiso (modelo)

> Yo, ______________________, autorizo que AcaTur publique mi nombre, mi oficio y mi imagen o retrato ilustrado en su aplicación y en su difusión turística, sin fines de lucro. Leí el texto que me acompaña y estoy de acuerdo. Puedo retirar este permiso en cualquier momento escribiendo a ______________________, y mi retrato se quitará en la siguiente actualización.
>
> Fecha: ____________  Firma: ______________________

No uses retratos de menores. El área jurídica debe revisar este texto antes de usarlo de forma oficial.
