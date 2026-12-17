---
name: learn:doc
description: Escribe un doc.md de estudio teórico sobre un concepto o área, para tomar decisiones: marco desde cero, buenas y malas prácticas, reconocer escenarios, cuándo implementar y cuándo no, alternativas, cómo medir y probar, tres escenarios de decisión con métricas y un quiz. No depende de un stack. Usar cuando el usuario pida un doc de estudio, entender un tema a fondo o saber cuándo y cómo conviene aplicarlo.
---

# Doc de estudio

El resultado es **un `doc.md`** que enseña un concepto o un área desde cero, con el objetivo de que quien lo lea pueda **decidir**: si conviene implementarlo, cuándo, cómo se integra con el resto del sistema y qué alternativas tiene. No enseña a programarlo en un stack concreto. Se escribe en el idioma y el registro del usuario.

Quien lee no conoce el tema. Cada término se **explica**, no se describe: después de leerlo el lector puede decir con sus palabras qué es, para qué sirve, cómo funciona y qué pasa sin él. Cada dato concreto lleva la fuente que lo respalda.

**El contenido tiene que ser útil.** Nada de ruido ni de relleno: si no se encuentra información sobre un aspecto, se avisa en las notas de entrega y la sección se omite. Cuando una omisión deja espacio, se profundiza en otro punto que sí tenga sustancia, pero sin forzarlo.

## Qué lleva y qué no

Lleva: marco teórico, buenas y malas prácticas, recomendaciones, cómo reconocer cada escenario, cómo evitar los errores comunes, la implementación temprana y la sobre-ingeniería, las alternativas, cómo medir y dar seguimiento, cómo gestionar y probar entornos o implementaciones, y escenarios de decisión. Puede mostrar código mínimo y verificado cuando el concepto no se ve sin él.

No lleva tareas, ni un repo de pruebas, ni instrucciones paso a paso de un stack. Los criterios de medición y de testing se dan como criterios (qué métrica indica qué problema, qué estrategia de prueba existe y qué cubre), no como comandos de una herramienta.

## Carpeta del tema

El destino es el directorio actual si ya tiene un `CONTEXT.md`; si no, `./<tema>/` (en minúsculas y con guiones), salvo que el usuario nombre otro. Esta skill escribe ahí solo lo suyo:

- `doc.md`, el resultado.
- `fuentes/research/`, la investigación del tema. Si ya existe, se usa y se completa; no se repite.
- `fuentes/doc/`, lo intermedio de esta skill: `ejemplos/` (código verificado), `diagramas/` (SVG con su HTML fuente), `glosario.md`, `doc.fuente.md`. Si el destino está en un repo, la carpeta `fuentes/` va a `.gitignore` solo si el usuario lo pide.

### CONTEXT.md

Si el destino tiene `CONTEXT.md`, es el pedido ya resuelto: tema, idioma, nivel del lector por eje, caso y, si las hay, fuentes del usuario. Se lee en lugar de repetir el cuestionario de nivel (paso 1). Ignorar los campos que no sean de esta skill (como el stack o un proyecto real): el doc no depende de ellos. Formato:

```markdown
# Contexto
- tema: transacciones
- idioma: español
- niveles: transacciones 2 (las usé con BEGIN y COMMIT), bases de datos 3
- caso: tienda con stock y pagos (opcional)
- fuentes del usuario: enlaces o rutas (opcional)
```

## Pasos

1. **Leer el pedido y medir al lector.** Sacar el tema, las fuentes que pasa el usuario y el destino. Si hay `CONTEXT.md`, tomar de ahí el nivel y seguir. Si no, preguntar con `AskUserQuestion` cuánto sabe el usuario del tema y de las áreas de las que depende, **de 1 a 5 ejes según el tema** (la herramienta admite hasta 4 preguntas por llamada: usar dos llamadas si hacen falta 5). Cada eje ofrece **tres niveles, cada uno con un ejemplo de lo que esa persona sabe hacer**, para que pueda dimensionarse:

   - Transacciones, nivel 1: "nunca oí hablar de ellas". Nivel 2: "sé que agrupan operaciones y las usé con `BEGIN` y `COMMIT`". Nivel 3: "elegí niveles de aislamiento y resolví un deadlock".

   El nivel decide el piso: lo que cae por encima del nivel del lector se explica completo, lo que cae por debajo se nombra. Si el tema no entra en un solo doc, proponer el recorte antes de seguir. Crear las carpetas del destino. Hecho cuando están anotados tema, nivel por eje y destino, y las carpetas existen.

2. **Elegir el caso**: el sistema, real o hipotético, del que salen los ejemplos y los escenarios. Si el usuario nombra uno (o `CONTEXT.md` lo trae), usarlo. Si no, inventar el más chico donde el tema importe, con nombres y números que se repiten iguales en todo el doc. Cada actor es una cosa real y nombrada (no "un proveedor", sino el que el lector conocería). Hecho cuando el caso explica por qué alguien necesitaría el tema, con una situación que se rompe sin él.

3. **Investigar.** Con TinyFish (`search`, `fetch_content`) si está, y si no con `WebSearch` y `WebFetch`. Si existe `fuentes/research/`, leerlo primero y buscar solo lo que falta. Reunir, en este orden:
   - las fuentes del usuario;
   - las **referencias** de [`learn:referencias-base`](../learn:referencias-base/referencias.md) que tocan el tema, incluidos los documentos personales que aporten algo (se leen solo las partes necesarias, según esa base);
   - las skills del tema, en `.claude/skills` del proyecto o las globales, que aportan criterio pero no se citan como fuente;
   - fuentes propias, buscadas siempre aunque las del usuario parezcan alcanzar: documentación oficial, specs, libros y artículos de referencia. Un artículo secundario entra solo si explica algo que la fuente primaria no explica.

   Buscar, además del concepto, lo que esta skill necesita para decidir: **alternativas** y cuándo conviene cada una, **señales de que hace falta** y de que todavía no, **errores y sobre-ingeniería** frecuentes, **qué medir** y qué umbrales publica una fuente, y **cómo se prueba**. Llevar cada dato concreto (un límite, un valor por defecto, un umbral) hasta su **dueño**: la fuente que lo define, en la versión que usa el doc, enlazada a la sección exacta. De cada nombre propio que el doc va a usar anotar qué es y por qué se usa acá.

   Armar la **escalera**: los conceptos ordenados por dependencia, desde lo que entiende alguien que recién llega hasta los límites, los modos de falla y las alternativas. Guardar el resumen en `fuentes/doc/`. Hecho cuando cada peldaño tiene su dueño, cada fuente del usuario está usada o anotada como "no aportó" con el motivo, y al menos una fuente propia sostiene algo del doc. Un aspecto sin información se anota como "sin información" y se omite del doc.

   **Fuente que no se puede leer.** Si una fuente del usuario, o una importante (la que es dueña de un dato que el doc necesita: documentación oficial, spec, una referencia de la base), no se puede abrir ni leer (error, bloqueo, login, archivo ilegible), frenar la investigación y pedir la intervención del usuario con `AskUserQuestion`: qué fuente falló, con qué error, y las salidas posibles (pegar el contenido, pasar el archivo o una ruta local, dar acceso, o descartarla). No avanzar hasta que la fuente se lea o el usuario la descarte: no se reemplaza por otra en silencio ni se anota como "no aportó". Una fuente descartada se anota como "descartada por el usuario" y se informa en la entrega.

4. **Verificar el código.** Solo si el doc va a mostrar código. Cada fragmento vive como archivo real en `fuentes/doc/ejemplos/` y llega a dos estados:
   - **Verificado**: compila o pasa el analizador con la herramienta real, en la versión que el doc nombra.
   - **Validado**: se ejecutó y su salida coincide con lo que el doc dice que pasa.

   Reglas: un fragmento se copia textual de un programa completo verificado; un ejemplo de lo que está mal se comprueba igual y da el error o el síntoma que el doc describe; si falta la herramienta, pedir permiso para instalarla, y un bloque que no llega a verificado se reescribe o se saca. Lo orientativo es no pasar de 5 fragmentos de hasta 15 líneas: el código solo entra si sin él el concepto no se ve. Al terminar, borrar las dependencias instaladas. Hecho cuando cada bloque tiene su estado, su comando y la versión de la herramienta anotados.

5. **Diseñar los diagramas.** Un diagrama entra donde el lector tendría que armarse el dibujo en la cabeza; si una tabla o un párrafo lo muestra igual de bien, queda uno solo. Siempre un **contexto de sistema** (cada actor con su ejemplo concreto y su responsabilidad); según el tema, flujo, secuencia, estados o comparación de alternativas. Los nombres y datos son los del caso. **Siempre con `diagram-design`**: es obligatoria siempre que se pueda, y no se dibuja a mano un diagrama que ella puede hacer. Antes de dibujar, comprobar que está instalada (`~/.claude/skills/diagram-design`). Si no está, preguntar con `AskUserQuestion` si el usuario quiere instalarla y esperar la respuesta; solo si no quiere instalarla, o si la instalación falla, dibujar el SVG a mano con `role="img"` y un `<title>`, y decirlo en la entrega. El estilo es fijo y está en [`estilo-diagramas.md`](estilo-diagramas.md): leerlo antes de dibujar; con él no se pregunta por el estilo. Invocarla para cada diagrama, comprobar el HTML con su `self_check.py` y exportarlo con `export_svg.py --system-fonts` a `fuentes/doc/diagramas/`. Se inserta con `![qué muestra el diagrama](fuentes/doc/diagramas/x.svg)`, justo después del párrafo que lo introduce. Las reglas de interfaz del usuario mandan sobre las de la skill de diagramas: sin "·" ni mayúsculas forzadas en los rótulos. Convertir cada SVG a imagen y mirarla:

   ```bash
   uv run --with pymupdf python -c "import pymupdf; pymupdf.open('d.svg')[0].get_pixmap(dpi=100).save('d.png')"
   ```

   Hecho cuando cada diagrama pasó el chequeo y en su imagen cada rótulo queda dentro de su forma y cada flecha llega a destino.

6. **Diseñar los escenarios de decisión.** Tres escenarios hipotéticos, cada uno en un contexto distinto del caso (o de otro), con **varias preguntas** de tres opciones sobre cuál es la mejor acción. El objetivo es ejercitar la toma de decisiones, así que:
   - El contexto lleva **métricas** que deciden la respuesta (latencia, tasa de error, volumen, costo, tamaño del equipo, plazos), en una tabla o en la prosa. Sin números el escenario no se puede decidir.
   - Una opción es la mejor **en ese contexto**. Las otras dos son razonables en otro contexto y peores en este. Ninguna es absurda.
   - Cada escenario incluye al menos una pregunta donde lo correcto es **no implementar todavía, medir antes o elegir lo más simple**, para ejercitar la sobre-ingeniería y la implementación temprana. Los tres escenarios no repiten la misma lección.
   - Al revelar la respuesta se explica por qué gana la correcta citando la métrica que decide, y por qué pierde cada otra.

   Hecho cuando cada pregunta se resuelve solo con el contexto y la teoría del doc, y las respuestas correctas están en posiciones distintas.

7. **Redactar** `fuentes/doc/doc.fuente.md` con el formato de abajo, recorriendo la escalera en orden. Escribir con la claridad de Martin Kleppmann, en estilo clásico: le mostrás al lector algo que podés ver y la transición de cada sección sale de la anterior. Un fragmento verificado se inserta con una línea `@@archivo@@` dentro de su bloque de código, relativa a `fuentes/doc/ejemplos/`. Armar con:

   ```bash
   python3 ~/.claude/skills/learn:doc/scripts/leccion.py armar fuentes/doc/doc.fuente.md doc.md --codigo fuentes/doc/ejemplos
   ```

   Reglas de explicación:
   - **Explicar un término** es decir qué es, para qué sirve, cómo funciona con un caso del lector y qué se rompe sin él.
   - **Presentar antes de nombrar.** Una fuente, un estándar o una empresa recibe, en un párrafo previo y propio, qué es y por qué el doc se apoya en ella.
   - Cada sección sin información se omite entera. No se llena con generalidades.

   Después, hacer el **glosario de control** en `fuentes/doc/glosario.md`: cada término técnico, en orden de aparición, con la línea donde se define. El lector tiene que encontrar la definición antes del primer uso. Una palabra usada con dos sentidos se aclara o se cambia.

   Hecho cuando cada peldaño de la escalera está en el doc, cada dato concreto tiene su enlace y cada término tiene su línea de definición.

8. **Editar** `doc.fuente.md`. Seguir [`edicion.md`](edicion.md) y después invocar `humanizer:humanizer` sobre la prosa, dejando intactos el código, los comandos, los enlaces y la estructura del quiz y de los escenarios. Luego pedir una segunda pasada con ese mismo archivo: con `codex` o `gemini` si están instalados, y si no con un subagente que reciba solo el doc, `edicion.md` y quién es el lector con su nivel. Revisar cada cambio contra el original antes de aceptarlo. Volver a armar. Hecho cuando las dos pasadas terminaron, ningún dato cambió de sentido y el doc está armado de nuevo.

9. **Comprobar el archivo final.** Las ediciones pueden tocar lo ya revisado, así que todo se comprueba sobre `doc.md`:

   ```bash
   python3 ~/.claude/skills/learn:doc/scripts/leccion.py comprobar doc.md --codigo fuentes/doc/ejemplos
   ```

   El script revisa que cada bloque de código esté en un archivo verificado, que no haya dependencias instaladas, las imágenes, los enlaces y sus anclas, las rayas largas, los marcadores, que no quede una sección de tareas, los tres escenarios con sus preguntas y el largo de las opciones del quiz. Después:
   - Si cambió un archivo de ejemplo después de verificarlo, compilarlo y ejecutarlo de nuevo.
   - Corregir o quitar los enlaces rotos. Si un sitio rechaza a `curl`, confirmar la página de otra forma.
   - Resolver los escenarios y el quiz leyendo solo el doc: cada respuesta tiene que salir del texto.
   - Hacer una lectura final como el lector del nivel más bajo elegido: cada término que no entienda sin salir del doc es un hueco a explicar.

   Hecho cuando el script termina sin problemas y lo demás pasa, o lo que quedó sin pasar está anotado con el motivo.

10. **Entregar.** Informar la ruta de `doc.md`, el caso elegido, el nivel del lector, los diagramas, qué bloques quedaron verificados y cuáles validados, **las secciones omitidas por falta de información**, las fuentes del usuario que no aportaron y qué herramienta hizo la segunda pasada.

## Formato

```markdown
# <Tema>

<Párrafo con la idea central: qué es, en palabras de quien recién llega.>

## Por qué te importa
<La situación del caso que se rompe sin este tema, con sus síntomas.>

## Antes de empezar
<Lo que hace falta saber según el nivel elegido. Avisar qué se puede saltear.>

## El sistema y sus actores
<Diagrama de contexto de sistema. Después, cada actor con su ejemplo concreto y su responsabilidad.>

## Marco teórico
### <Concepto>
<Explicado: qué es, para qué sirve, cómo funciona con el caso, qué se rompe sin él. Diagrama donde ayude.>

## Cuándo implementarlo y cuándo no
<Señales de que hace falta, señales de que es pronto, cómo se integra con el resto del sistema, la implementación temprana y la sobre-ingeniería.>

## Reconocer el escenario
<Cada escenario típico con cómo identificarlo y qué opción conviene.>

## Alternativas
<Qué otras opciones hay, cuándo conviene cada una y qué se pierde. Tabla comparativa si ayuda.>

## Buenas y malas prácticas
<Cada práctica con el escenario donde se ve y la razón. Errores comunes y cómo evitarlos.>

## Medir y dar seguimiento
<Qué medir, con qué umbrales, qué registrar para reconstruir un caso.>

## Gestión y testing
<Cómo se gestionan los entornos y las implementaciones y qué estrategias de prueba existen, qué cubre cada una.>

## Decisiones
### Escenario 1. <Nombre>
<Contexto hipotético con métricas, en prosa o tabla.>

**1.1. <Qué conviene hacer>**
- <Opción>
- <Opción>
- <Opción>
<details class="girar"><summary>Ver respuesta</summary>La correcta es la <primera, segunda o tercera>. <Por qué, citando la métrica, y por qué no cada otra.></details>

**1.2. <...>**

### Escenario 2. <Nombre>
### Escenario 3. <Nombre>

## Quiz
**1. <Pregunta>**
- <Cuatro opciones>
<details><summary>Ver respuesta</summary>La correcta es la <primera, segunda, tercera o cuarta>. <...></details>

## Resumen
## Fuentes
```

- **Secciones**: las del medio se omiten si no hay información útil; `Decisiones`, `Quiz`, `Resumen` y `Fuentes` siempre están.
- **Bloques de código**: llevan lenguaje y, si son un archivo, su nombre (` ```ts conexion.ts `).
- **Figuras**: los esquemas van como diagrama SVG, nunca en ASCII. Las listas y tablas se escriben en Markdown.
- **Conceptos clave**: las definiciones y los casos borde importantes van en una cita (`> `).
- **Respuesta girada**: la respuesta de cada pregunta de un escenario lleva la marca `class="girar"` en el `<details>`, que le dice a md2pdf que la imprima boca abajo, como la del quiz. Siempre en una sola línea.
- **Decisiones**: exactamente tres escenarios, de 2 preguntas o más cada uno, con tres opciones y la correcta en distinta posición. La respuesta va en **una sola línea**, y la correcta nunca se nota por ser la más larga.
- **Quiz**: de 4 a 5 preguntas de dificultad media, que exijan entender el tema, sin trampas. Con código, al menos una de "¿qué imprime?" y una de "¿dónde está el bug?"; sin código, preguntas de concepto. Cada pregunta tiene 4 opciones, con la correcta en distinta posición, y al menos dos desarrolladas por igual. Respuesta en una sola línea: `<details><summary>Ver respuesta</summary>La correcta es la <primera, segunda, tercera o cuarta>. <Por qué, y por qué cada otra no.></details>`.
- **Fuentes**: es la última sección e incluye cada fuente usada, propia o del usuario.
