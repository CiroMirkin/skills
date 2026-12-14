# Estilo de los diagramas

Es el estilo de todos los diagramas de `learn:doc` y `learn:dev`. Cuenta como la respuesta a la pregunta de estilo de `diagram-design`: no se vuelve a preguntar y reemplaza sus colores y tipografías por defecto. El resto de esa skill (tipo de diagrama, presupuesto de complejidad, reglas de conectores y chequeo) se aplica igual.

- **Color**: solo blanco, negro y gris. Fondo `#ffffff`, texto y trazos `#000000`. Rellenos: `#ffffff`, `#d9d9d9` y `#333333` (sobre este, texto `#ffffff`). Sin texto gris. `md2pdf` rechaza un SVG con color; no se usa `--color` para saltear ese control.
- **Letra**: `Helvetica, Arial, sans-serif` en todo. Sin monoespaciada, serif ni Google Fonts. Nombre de un nodo 14 en negrita; subtítulos y rótulos 12.
- **Cajas**: trazo `1.5`, `rx="6"`. El foco (uno por diagrama) va con relleno `#333333`; los almacenes y actores de apoyo, `#d9d9d9`; lo externo, borde discontinuo `6,4`; el resto, blanco.
- **Flechas**: negras, trazo `1.5`; la del camino principal, `3`; respuestas, avisos y pasos opcionales, discontinuas `6,4`. Recta con `<line>` o codo de radio 8 con `<path>`, y la punta siempre como `<polygon>` de 8 por 6. Sin `marker-end`: `md2pdf` no dibuja los marcadores de un `<path>`.
- **Rótulos**: en minúscula salvo nombres propios, sobre un `<rect>` blanco que no toca la flecha.
- **Leyenda**: si hay más de un tipo de caja o de trazo, una tira abajo con una muestra de cada uno.
- **Tamaño**: `viewBox` de 720 a 800 de ancho, para que la letra se lea en la hoja.
- **Página fuente**: el HTML es autocontenido, con el título en la misma letra y arriba el tipo de diagrama en una línea chica.
