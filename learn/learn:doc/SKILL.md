---
name: learn:doc
description: Divide un tema en conceptos y escribe un doc de estudio teórico aislado por cada uno (01-<concepto>.md), para tomar decisiones: marco desde cero, buenas y malas prácticas, cuándo implementar y cuándo no, alternativas, cómo medir y probar, un escenario de decisión con métricas y un quiz. No depende de un stack. Usar cuando el usuario pida un doc de estudio, entender un tema a fondo o saber cuándo y cómo conviene aplicarlo.
---

# Docs de estudio

El resultado es **un doc atómico por concepto**: un tema con cinco conceptos da cinco docs. Cada uno enseña su concepto desde cero, con el objetivo de que quien lo lea pueda **decidir**: si conviene implementarlo, cuándo, cómo se integra con el resto del sistema y qué alternativas tiene. No enseña a programarlo en un stack concreto. Se escribe en el idioma y el registro del usuario.

Quien lee no conoce el tema. Cada término se **explica**, no se describe: después de leerlo el lector puede decir con sus palabras qué es, para qué sirve, cómo funciona y qué pasa sin él. Cada dato concreto lleva la fuente que lo respalda.

**Atómico** quiere decir dos cosas:

- **Un solo concepto.** La unidad es el concepto: todo lo que está en el doc sirve para responder su pregunta, y el concepto se explica completo, con la extensión que necesite. Si una sección responde otra pregunta, hay otro concepto adentro y se vuelve al mapa (paso 3).
- **Aislado.** Se entiende como si fuera el único doc que existe. Lo que necesita de otro concepto lo explica ahí mismo, en una a tres oraciones y solo en la medida en que lo usa. Puede nombrar otro concepto (RBAC nombra a ABAC como alternativa), siempre con esa explicación al lado. El orden de lectura recomendado vive en un solo lugar, el número del nombre del archivo.

**El contenido tiene que ser útil.** Nada de ruido ni de relleno: si no se encuentra información sobre un aspecto, se avisa en las notas de entrega y la sección se omite. Cuando una omisión deja espacio, se profundiza en otro punto que sí tenga sustancia, pero sin forzarlo.

## Qué lleva y qué no

Cada doc lleva, sobre su concepto: marco teórico, buenas y malas prácticas, recomendaciones, cómo reconocer cada escenario, cómo evitar los errores comunes, la implementación temprana y la sobre-ingeniería, las alternativas, cómo medir y dar seguimiento, cómo gestionar y probar entornos o implementaciones, y un escenario de decisión. Puede mostrar código mínimo y verificado cuando el concepto no se ve sin él.

No lleva tareas, ni un repo de pruebas, ni instrucciones paso a paso de un stack. Los criterios de medición y de testing se dan como criterios (qué métrica indica qué problema, qué estrategia de prueba existe y qué cubre), no como comandos de una herramienta.

## Carpeta del tema

El destino es el directorio actual si ya tiene un `CONTEXT.md`; si no, `./<tema>/` (en minúsculas y con guiones), salvo que el usuario nombre otro. Esta skill escribe ahí solo lo suyo:

- `01-<concepto>.md`, `02-<concepto>.md`, etc., el resultado: dos dígitos con el orden recomendado y el nombre del concepto en minúsculas y con guiones. Lleva número aunque haya uno solo.
- `fuentes/research/`, la investigación del tema, que escribe o completa `learn:research`.
- `fuentes/doc/conceptos.md`, el mapa de conceptos. Si ya existe, seguir con los pendientes sin rehacer los escritos, salvo que el usuario lo pida.
- `fuentes/doc/<concepto>/`, lo intermedio de cada doc, sin número para poder reordenar: `ejemplos/` (código verificado), `diagramas/` (SVG con su HTML fuente), `glosario.md`, `doc.fuente.md`. Si el destino está en un repo, la carpeta `fuentes/` va a `.gitignore` solo si el usuario lo pide.

### CONTEXT.md

Si el destino tiene `CONTEXT.md`, es el pedido ya resuelto: tema, idioma, nivel del lector por eje, caso y, si las hay, fuentes del usuario. Se lee en lugar de repetir el cuestionario de nivel (paso 1); si viene de `learn:research`, todavía no trae `niveles` ni `caso`. Ignorar los campos que no sean de esta skill (como el stack o un proyecto real): el doc no depende de ellos. Formato:

```markdown
# Contexto
- tema: transacciones
- idioma: español
- niveles: transacciones 2 (las usé con BEGIN y COMMIT), bases de datos 3
- caso: tienda con stock y pagos (opcional)
- fuentes del usuario: enlaces o rutas (opcional)
```

## Pasos

1. **Leer el pedido y medir al lector.** Sacar el tema, las fuentes que pasa el usuario y el destino. Si `CONTEXT.md` trae `niveles`, tomarlos y seguir. Si no los trae, o no hay `CONTEXT.md`, preguntar con `AskUserQuestion` cuánto sabe el usuario del tema y de las áreas de las que depende, **de 1 a 5 ejes según el tema** (la herramienta admite hasta 4 preguntas por llamada: usar dos llamadas si hacen falta 5). Cada eje ofrece **tres niveles, cada uno con un ejemplo de lo que esa persona sabe hacer**, para que pueda dimensionarse:

   - Transacciones, nivel 1: "nunca oí hablar de ellas". Nivel 2: "sé que agrupan operaciones y las usé con `BEGIN` y `COMMIT`". Nivel 3: "elegí niveles de aislamiento y resolví un deadlock".

   El nivel decide el piso: lo que cae por encima del nivel del lector se explica completo, lo que cae por debajo se nombra. Crear las carpetas del destino y escribir `CONTEXT.md`, o sumarle las líneas que falten. Hecho cuando `CONTEXT.md` tiene el tema y el nivel por eje, y las carpetas existen.

2. **Investigar.** Invocar `learn:research` con la herramienta `Skill`, con el destino y este encargo: alternativas y cuándo conviene cada una, señales de que hace falta y de que es pronto, errores y sobre-ingeniería frecuentes, qué medir con qué umbrales y cómo se prueba, sin depender de un stack. Usa `fuentes/research/` si ya existe y busca solo lo que falta. Después leer `escalera.md`, `notas.md` y `fuentes.md`. Hecho cuando `learn:research` cumplió el criterio de su paso 3.

3. **Hacer el mapa de conceptos.** Recorrer la escalera y decidir, peldaño por peldaño, si es un **concepto** o una **parte**:
   - Es un **concepto**, y lleva su propio doc, si alguien lo buscaría o lo aplicaría sin los demás, y tiene su propio "cuándo sí y cuándo no".
   - Es una **parte**, y va dentro del doc del concepto que la usa, si solo tiene sentido ahí. Opciones que se explican en un párrafo y responden la misma pregunta (media, mediana y moda) son partes de un concepto: la elección entre ellas.

   La prueba de que el corte está bien: cada concepto responde **una sola pregunta** del lector, que se escribe sin "y". Para calibrar:

   | Tema pedido | Conceptos, un doc cada uno | Partes, dentro de un doc |
   |---|---|---|
   | Smoke test | smoke test | qué verifica, pasa o falla, su lugar en el pipeline |
   | Método A3 | A3, causa raíz con 5 porqués, ADR, elegir entre documentos de decisión | casillas y tipos de A3 |
   | Roles y permisos | denegar por defecto, RBAC, ABAC, ReBAC, Row Level Security, OWASP API Top 10 | matriz de permisos, dentro de RBAC |
   | Describir ventas | distribución de frecuencias, tendencia central, dispersión, percentiles y valores atípicos | histograma, varianza, diagrama de caja |

   Ordenarlos por dependencia, del que menos supone al que más, y escribir `fuentes/doc/conceptos.md`: por concepto, su número de orden, su nombre de archivo, su pregunta, los peldaños que cubre y su estado (pendiente, escrito). Si hay más de uno, mostrar la lista con las preguntas en un `AskUserQuestion` y que el usuario elija entre escribir todos, solo algunos o cambiar el corte. Los que no se escriben ahora quedan pendientes en el mapa, para seguir otro día. Hecho cuando cada peldaño está asignado a un concepto y el usuario aprobó el mapa.

4. **Elegir el caso**: el sistema, real o hipotético, del que salen los ejemplos y el escenario. Si el usuario nombra uno (o `CONTEXT.md` lo trae), usarlo. Si no, inventar el más chico donde el tema importe, con nombres y números que se repiten iguales. Cada actor es una cosa real y nombrada (no "un proveedor", sino el que el lector conocería). El mismo caso sirve para todos los conceptos donde encaje; cada doc lo presenta desde cero, solo con los actores que su concepto usa. Hecho cuando el caso muestra, para cada concepto, una situación que se rompe sin él.

**Los pasos 5 a 10 se hacen completos para un concepto antes de empezar el siguiente**, en el orden del mapa. En ellos, `<concepto>` es el nombre sin número (`rbac`) y `NN-<concepto>.md` el doc (`02-rbac.md`).

5. **Verificar el código.** Solo si el doc va a mostrar código. Cada fragmento vive como archivo real en `fuentes/doc/<concepto>/ejemplos/` y llega a dos estados:
   - **Verificado**: compila o pasa el analizador con la herramienta real, en la versión que el doc nombra.
   - **Validado**: se ejecutó y su salida coincide con lo que el doc dice que pasa.

   Reglas: un fragmento se copia textual de un programa completo verificado; un ejemplo de lo que está mal se comprueba igual y da el error o el síntoma que el doc describe; si falta la herramienta, pedir permiso para instalarla, y un bloque que no llega a verificado se reescribe o se saca. Lo orientativo es no pasar de 5 fragmentos de hasta 15 líneas: el código solo entra si sin él el concepto no se ve. Al terminar, borrar las dependencias instaladas. Hecho cuando cada bloque tiene su estado, su comando y la versión de la herramienta anotados.

6. **Diseñar los diagramas.** Un diagrama entra donde el lector tendría que armarse el dibujo en la cabeza; si una tabla o un párrafo lo muestra igual de bien, queda uno solo. Siempre un **contexto de sistema** (cada actor que el concepto usa, con su ejemplo concreto y su responsabilidad); según el concepto, flujo, secuencia, estados o comparación de alternativas. Los nombres y datos son los del caso. **Siempre con `diagram-design`**: es obligatoria siempre que se pueda, y no se dibuja a mano un diagrama que ella puede hacer. Antes de dibujar, comprobar que está instalada (`~/.claude/skills/diagram-design`). Si no está, preguntar con `AskUserQuestion` si el usuario quiere instalarla y esperar la respuesta; solo si no quiere instalarla, o si la instalación falla, dibujar el SVG a mano con `role="img"` y un `<title>`, y decirlo en la entrega. El estilo es fijo y está en [`estilo-diagramas.md`](estilo-diagramas.md): leerlo antes de dibujar; con él no se pregunta por el estilo. Invocarla para cada diagrama, comprobar el HTML con su `self_check.py` y exportarlo con `export_svg.py --system-fonts` a `fuentes/doc/<concepto>/diagramas/`. Se inserta con `![qué muestra el diagrama](fuentes/doc/<concepto>/diagramas/x.svg)`, justo después del párrafo que lo introduce. Las reglas de interfaz del usuario mandan sobre las de la skill de diagramas: sin "·" ni mayúsculas forzadas en los rótulos. Convertir cada SVG a imagen y mirarla:

   ```bash
   uv run --with pymupdf python -c "import pymupdf; pymupdf.open('d.svg')[0].get_pixmap(dpi=100).save('d.png')"
   ```

   Hecho cuando cada diagrama pasó el chequeo y en su imagen cada rótulo queda dentro de su forma y cada flecha llega a destino.

7. **Diseñar el escenario de decisión.** Un escenario hipotético, en un contexto distinto del que usa el marco teórico, con **2 o 3 preguntas** de tres opciones sobre cuál es la mejor acción. El objetivo es ejercitar la toma de decisiones, así que:
   - El contexto lleva **métricas** que deciden la respuesta (latencia, tasa de error, volumen, costo, tamaño del equipo, plazos), en una tabla o en la prosa. Sin números el escenario no se puede decidir.
   - Una opción es la mejor **en ese contexto**. Las otras dos son razonables en otro contexto y peores en este. Ninguna es absurda.
   - Al menos una pregunta es de las que se responden con **no implementar todavía, medir antes o elegir lo más simple**, para ejercitar la sobre-ingeniería y la implementación temprana. Con varios docs, cada escenario ejercita una lección distinta.
   - Al revelar la respuesta se explica por qué gana la correcta citando la métrica que decide, y por qué pierde cada otra.

   Hecho cuando cada pregunta se resuelve solo con el contexto y la teoría del doc, y las respuestas correctas están en posiciones distintas.

8. **Redactar** `fuentes/doc/<concepto>/doc.fuente.md` con el formato de abajo, recorriendo en orden los peldaños que el mapa le asigna. Antes, anotar en su `glosario.md` qué es cada nombre propio que el doc va a usar y por qué se usa acá; un aspecto marcado "sin información" se omite. Escribir con la claridad de Martin Kleppmann, en estilo clásico: le mostrás al lector algo que podés ver y la transición de cada sección sale de la anterior. Un fragmento verificado se inserta con una línea `@@archivo@@` dentro de su bloque de código, relativa a su carpeta `ejemplos/`. Armar con:

   ```bash
   python3 ~/.claude/skills/learn:doc/scripts/leccion.py armar fuentes/doc/<concepto>/doc.fuente.md NN-<concepto>.md --codigo fuentes/doc/<concepto>/ejemplos
   ```

   Reglas de explicación:
   - **Explicar un término** es decir qué es, para qué sirve, cómo funciona con un caso del lector y qué se rompe sin él.
   - **Presentar antes de nombrar.** Una fuente, un estándar o una empresa recibe, en un párrafo previo y propio, qué es y por qué el doc se apoya en ella.
   - Cada sección sin información se omite entera. No se llena con generalidades.

   Después, completar el **glosario de control** en ese `glosario.md`: cada término técnico, en orden de aparición, con la línea donde se define. El lector tiene que encontrar la definición antes del primer uso. Una palabra usada con dos sentidos se aclara o se cambia.

   Hecho cuando cada peldaño asignado está en el doc, todo párrafo ayuda a responder la pregunta del concepto, cada dato concreto tiene su enlace y cada término tiene su línea de definición.

9. **Editar** `doc.fuente.md`. Seguir [`edicion.md`](edicion.md) y después invocar `humanizer:humanizer` sobre la prosa, dejando intactos el código, los comandos, los enlaces y la estructura del quiz y del escenario. Luego pedir una segunda pasada con ese mismo archivo: con `codex` o `gemini` si están instalados, y si no con un subagente que reciba solo el doc, `edicion.md` y quién es el lector con su nivel. Como no vio los otros docs, pedirle también que señale todo lo que no se entienda con ese doc solo. Revisar cada cambio contra el original antes de aceptarlo. Volver a armar. Hecho cuando las dos pasadas terminaron, ningún dato cambió de sentido y el doc está armado de nuevo.

10. **Comprobar el archivo final.** Las ediciones pueden tocar lo ya revisado, así que todo se comprueba sobre `NN-<concepto>.md`:

    ```bash
    python3 ~/.claude/skills/learn:doc/scripts/leccion.py comprobar NN-<concepto>.md --codigo fuentes/doc/<concepto>/ejemplos
    ```

    El script revisa el nombre del archivo, que el doc esté aislado, que cada bloque de código esté en un archivo verificado, que no haya dependencias instaladas, las imágenes, los enlaces y sus anclas, las rayas largas, los marcadores, que no quede una sección de tareas, el escenario con sus preguntas y el largo de las opciones del quiz. Después:
    - Escribir al lado de cada sección, en `glosario.md`, qué pregunta responde. Todas tienen que ser la del concepto o una parte de ella; la que responda otra sale a su propio concepto en el mapa.
    - Si cambió un archivo de ejemplo después de verificarlo, compilarlo y ejecutarlo de nuevo.
    - Corregir o quitar los enlaces rotos. Si un sitio rechaza a `curl`, confirmar la página de otra forma.
    - Resolver el escenario y el quiz leyendo solo el doc: cada respuesta tiene que salir del texto.
    - Hacer una lectura final como el lector del nivel más bajo elegido: cada término que no entienda sin salir del doc es un hueco a explicar.

    Hecho cuando el script termina sin problemas y lo demás pasa, o lo que quedó sin pasar está anotado con el motivo. Marcar el concepto como escrito en `conceptos.md` y seguir con el siguiente.

11. **Entregar.** Informar la lista de docs en orden, cada uno con su pregunta, los conceptos pendientes, el caso elegido, el nivel del lector, los diagramas, qué bloques quedaron verificados y cuáles validados, **las secciones omitidas por falta de información**, las fuentes del usuario que no aportaron o que descartó, y qué herramienta hizo la segunda pasada.

## Formato

```markdown
# <Concepto>

<Párrafo con la idea central: qué es, en palabras de quien recién llega.>

## Por qué te importa
<La situación del caso que se rompe sin este tema, con sus síntomas.>

## Antes de empezar
<Lo que hace falta saber según el nivel elegido, explicado acá en una a tres oraciones cada cosa.>

## El sistema y sus actores
<Diagrama de contexto de sistema. Después, cada actor con su ejemplo concreto y su responsabilidad.>

## Marco teórico
### <Parte del concepto>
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
- **Respuesta girada**: la respuesta de cada pregunta del escenario lleva la marca `class="girar"` en el `<details>`, que le dice a md2pdf que la imprima boca abajo, como la del quiz. Siempre en una sola línea.
- **Decisiones**: un escenario con 2 o 3 preguntas, de tres opciones y la correcta en distinta posición. La respuesta va en **una sola línea**, y la correcta nunca se nota por ser la más larga.
- **Quiz**: de 4 a 5 preguntas de dificultad media, que exijan entender el tema, sin trampas. Con código, al menos una de "¿qué imprime?" y una de "¿dónde está el bug?"; sin código, preguntas de concepto. Cada pregunta tiene 4 opciones, con la correcta en distinta posición, y al menos dos desarrolladas por igual. Respuesta en una sola línea: `<details><summary>Ver respuesta</summary>La correcta es la <primera, segunda, tercera o cuarta>. <Por qué, y por qué cada otra no.></details>`.
- **Fuentes**: es la última sección e incluye cada fuente usada, propia o del usuario.
