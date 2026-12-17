---
name: learn:dev
description: Genera dos HTML de estudio (fundamentos.html y avanzado.html) y un proyecto ejecutable que enseñan a implementar un concepto en un stack concreto, por ejemplo transacciones con Prisma y PostgreSQL. Fundamentos explica el concepto en el stack con una escalera de mini tareas validadas por tests. Avanzado cubre la implementación completa, errores, seguridad, mantenimiento, testing, medición y límites. Opcionalmente enlaza el repo real del usuario. Usar cuando el usuario pida aprender a implementar o entender cómo funciona algo en un stack.
---

# Learn dev

El resultado son **dos `.html` que se abren sin conexión** y un **proyecto ejecutable** que los acompaña. Enseñan a **implementar y operar** un concepto en un stack concreto: lo suficiente para actuar de manera profesional, definir los detalles de la implementación, explicar qué se hizo y cómo funciona, y conocer sus limitaciones y puntos débiles. No profundiza lo necesario para decidir la arquitectura: eso es teoría de decisión y no lo cubre esta skill. Se escribe en el idioma y el registro del usuario.

- `fundamentos.html`: el concepto explicado **aplicado al stack**, con diagramas y modelos de código, y una **escalera de práctica** de mini tareas validadas por tests.
- `avanzado.html`: la **implementación completa** en el proyecto de ejemplo, los ejercicios de error, la **seguridad** (si el tema la tiene), mantenimiento, testing, medición y seguimiento concretos, y los **límites y puntos débiles**. Con un repo real enlazado suma el código del proyecto y puede cerrar con una tarea.
- `proyecto/`: el código ejecutable de ambos, con su base de datos en Docker, los modelos, los escalones con sus tests, las soluciones y el programa de ejemplo.

Cada página se explica **sola**: avanzado repite en un párrafo lo mínimo del concepto y nunca manda a fundamentos, ni al revés. Se recomienda leer fundamentos primero, pero no hace falta.

**El contenido tiene que ser útil.** Nada de ruido ni de relleno: si no se encuentra información sobre un aspecto (por ejemplo, riesgos de seguridad del tema en ese stack), se informa en la entrega y la sección se omite. Cuando una omisión deja espacio, se profundiza en otro punto con sustancia, pero sin forzarlo.

Cada afirmación tiene un **dueño**: la fuente que la define, en la versión que usa el stack y enlazada a la sección exacta, o la salida de un comando que se ejecutó. Lo que no tiene dueño no entra. El **libro de afirmaciones** (`fuentes/dev/verificacion.md`) lleva una fila por cada dato concreto: afirmación, dueño, estado.

Requiere un **stack concreto** (tecnologías con versión). Sin stack no hay implementación que enseñar: avisar y pedirlo antes de seguir. El **repo real** del usuario es opcional: solo se usa si el usuario lo nombra o lo enlaza, nunca se infiere del directorio actual, y **no reemplaza** al proyecto de ejemplo. Es de **solo lectura**: cualquier prueba corre en una copia dentro de `fuentes/dev/`.

## Carpeta del tema

El destino es el directorio actual si ya tiene un `CONTEXT.md`; si no, `./<tema>/` (en minúsculas y con guiones), salvo que el usuario nombre otro. Esta skill escribe ahí solo lo suyo:

- `fundamentos.html`, `avanzado.html` y `proyecto/`.
- `fuentes/research/`, la investigación del tema. Si ya existe, se usa y se completa; no se repite.
- `fuentes/dev/`, lo intermedio de esta skill: `verificacion.md`, `diagramas/`, `fundamentos.fuente.html`, `avanzado.fuente.html` y, si hay repo real, `copia-real/`.

### CONTEXT.md

Si el destino tiene `CONTEXT.md`, es el pedido ya resuelto: se lee en lugar de repetir el cuestionario de nivel (paso 1). Formato:

```markdown
# Contexto
- tema: transacciones
- idioma: español
- stack: Prisma 6.2, PostgreSQL 16, Node 22 (una tecnología con su versión por línea)
- niveles: transacciones 2 (las usé con BEGIN y COMMIT), Prisma 1, PostgreSQL 3
- repo real: /ruta/al/repo (opcional)
- fuentes del usuario: enlaces o rutas (opcional)
```

## Pasos

1. **Leer el pedido y medir al lector.** Sacar el tema, el stack, el repo real si lo hay y las fuentes del usuario. Si hay `CONTEXT.md`, tomar de ahí todo eso y seguir. Mirar `memoria/INDEX.md`: si ya hay una lección del mismo tema y stack, ofrecerla con `AskUserQuestion` (abrirla con `xdg-open` o rehacerla). Si no hay stack, avisar y pedirlo. Después preguntar con `AskUserQuestion` cuánto sabe el usuario del tema y de cada tecnología del stack, **de 1 a 5 ejes según el tema** (la herramienta admite hasta 4 preguntas por llamada: usar dos llamadas si hacen falta 5; para transacciones con Prisma: transacciones, Prisma, PostgreSQL). Cada eje ofrece **tres niveles, cada uno con un ejemplo de lo que esa persona sabe hacer**:

   - Transacciones, nivel 1: "nunca oí hablar de ellas". Nivel 2: "sé que agrupan operaciones y las usé con `BEGIN` y `COMMIT`". Nivel 3: "elegí niveles de aislamiento y resolví un deadlock".

   El nivel fija el piso: lo que cae por encima se explica completo, lo que cae por debajo se nombra. También fija el primer escalón de la práctica (paso 4). Comprobar que están las herramientas del stack (Node, Docker, el motor de datos o lo que haga falta) y avisar si falta algo antes de instalar nada. Crear las carpetas del destino. Hecho cuando están anotados tema, stack con versiones, nivel por eje, repo real (si hay) y destino, y las herramientas están listas o el usuario sabe qué falta.

2. **Leer el repo real.** Solo si hay uno. Leer sus reglas (`CLAUDE.md`, `AGENTS.md`, glosario) y obedecerlas: si mandan leer la documentación local de una librería antes de escribir, esa documentación es una fuente. Anotar la versión de cada tecnología desde el lockfile y el `git rev-parse --short HEAD`. Buscar todos los lugares donde aparece el tema, leerlos completos y elegir **de 2 a 4 fragmentos** de hasta 40 líneas, de lo típico a lo difícil, cada uno con `ruta:líneas` y la razón por la que enseña algo. Apartar dos candidatos más:
   - un **hallazgo real**: un error, una mala práctica o una mejora posible en el código del repo. Entra solo si está **reproducido** (un test existente que falla, un script en la copia, o el recorrido línea por línea de un caso concreto); sin reproducción es una sospecha y se saca.
   - el **objetivo de la tarea** (paso 6).

   Si el repo no tiene al menos 2 fragmentos útiles del tema, la sección `codigo-real` se omite. Hecho cuando cada fragmento tiene ruta, líneas, razón y commit, y cada hallazgo está reproducido o descartado.

3. **Investigar.** Con TinyFish (`search`, `fetch_content`) si está, y si no con `WebSearch` y `WebFetch`. Si existe `fuentes/research/`, leerlo primero y buscar solo lo que falta. Reunir las fuentes del usuario, las **referencias** de [`learn:referencias-base`](../learn:referencias-base/referencias.md) que tocan el tema (incluidos los documentos personales que aporten algo, leídos solo en las partes necesarias, según esa base), la documentación local que mandó el repo y la documentación oficial de cada tecnología en la versión que usa el stack. Armar la **escalera**: los conceptos ordenados por dependencia, desde lo que entiende quien recién llega hasta los límites, los modos de falla y las alternativas que el límite del stack obliga a nombrar. Sumar:
   - el **idioma** de cada tecnología: la forma que la documentación recomienda y las buenas prácticas que el lector tiene que copiar desde la primera línea (con Prisma: el cliente `tx` del callback en lugar de `prisma`, `findUniqueOrThrow` en lugar de `findUnique` seguido de un chequeo de `null`);
   - los **puntos débiles y la seguridad** de ese tema en ese stack: qué se expone, cómo se rompe, qué defensa existe y hasta dónde llega. Si ninguna fuente documenta un riesgo, la sección `seguridad` se omite;
   - lo operativo: qué cambia entre versiones, cómo se prueba y qué se mide con ese stack (consultas, métricas, logs).

   Llevar cada dato concreto (un valor por defecto, un límite, un comportamiento) hasta su dueño y anotarlo en el libro. Un artículo secundario entra solo si explica algo que la fuente primaria no explica. De cada nombre propio que la lección va a usar, anotar qué es y por qué se usa acá, porque la lección lo presenta antes de nombrarlo. Un anti-patrón se llama así solo si una fuente lo define con ese nombre. Hecho cuando cada peldaño tiene su dueño y al menos una fuente propia sostiene algo de la lección. Un aspecto sin información se anota como "sin información" y se omite.

   **Fuente que no se puede leer.** Si una fuente del usuario, o una importante (la que es dueña de un dato que la lección necesita: documentación oficial, spec, una referencia de la base), no se puede abrir ni leer (error, bloqueo, login, archivo ilegible), frenar la investigación y pedir la intervención del usuario con `AskUserQuestion`: qué fuente falló, con qué error, y las salidas posibles (pegar el contenido, pasar el archivo o una ruta local, dar acceso, o descartarla). No avanzar hasta que la fuente se lea o el usuario la descarte: no se reemplaza por otra en silencio ni se anota como "no aportó". Una fuente descartada se anota como "descartada por el usuario" en el libro y en la sección de fuentes.

4. **Diseñar la práctica.** La **escalera de práctica** de 4 a 6 escalones: la escalera de conceptos del paso 3 hecha ejercicio, un escalón de concepto por cada escalón de práctica. Cada escalón es una mini tarea de una de tres clases: **ejecutar** esto y observar, **completar** este hueco, o **escribir** esto. Cada uno agrega **una sola pieza** a lo que el escalón anterior ya practicó, y se valida con un test que arranca **red** y termina **green**.
   - **Mismo stack, dominio reducido.** Los escalones usan el lenguaje, la librería y el motor de datos del stack. El dominio es el del proyecto de ejemplo (paso 5), reducido a las tablas y los campos que el escalón necesita (`data-dominio="ejemplo"`). Si hay repo real, algunos escalones pueden usar un recorte de su dominio (`data-dominio="real"`), nunca todos.
   - **El primer escalón** es el más chico que resuelve alguien del nivel medido en el paso 1. **El último** queda a una sola pieza del primer fragmento real, o del programa aplicado de la implementación.
   - **Piezas.** Hacer la lista de piezas que usan la implementación (paso 5) y, si hay, los fragmentos reales del paso 2 (por ejemplo: leer y escribir en la misma transacción, revertir ante un error, validar dentro de la transacción, opciones de aislamiento). Cada pieza se practica en algún escalón **antes** de que el lector la vea en un fragmento; el fragmento que usa una pieza sin escalón se reordena, se parte o se aparta.
   - **Un modelo por escalón, que vive en el concepto.** El lector escribe lo que ya vio escrito: cada pieza y cada idioma del paso 3 aparece en un **modelo**, un programa completo y corrido, en `proyecto/modelo/NN-nombre.ts`. El modelo cumple en el concepto el mismo rol que un diagrama: es la forma en código de lo que el párrafo explica, así que la lección lo muestra **dentro del peldaño que ilustra** (paso 8) y el escalón solo lo enlaza. El modelo resuelve otra operación que la del escalón (con el mismo idioma, otra tabla u otra cuenta), así el escalón sigue pidiendo pensar. Los archivos de partida y las soluciones usan el mismo idioma que los modelos; el hueco es solo la pieza nueva.
   - **Cada escalón** trae su archivo de partida con huecos, su test, su comando de comprobación y su solución en `soluciones/`. Va en `proyecto/practica/NN-nombre/`. Tiene una o dos ayudas: releer una sección del concepto, o una pregunta. Ninguna lleva código de la solución.
   - **La carpeta `proyecto/` se entrega autosuficiente**: un `docker-compose.yml` con la base de datos en un puerto propio (que no choque con el de un repo real), un `README.md` con requisitos, pasos para iniciar, cómo correr cada escalón y qué hacer si algo falla, y un script `preparar` que levanta la base, crea las tablas y genera lo que haga falta. El README lleva una sección por escalón con su archivo, qué hacer y su comando exacto (`npx vitest run practica/NN`). `leccion.py ejemplo proyecto/` comprueba todo esto. Se prueba desde una carpeta limpia: copiarla, `npm install`, `npm run preparar` y correr los escalones. `fundamentos.html` enlaza ese README (`proyecto/README.md`) desde el resumen.

   Resolver cada escalón uno mismo. Hecho cuando `leccion.py ejemplo proyecto/` termina sin problemas, la carpeta arranca desde cero con los comandos del README, cada test está **red** en el archivo de partida y **green** con la solución, cada escalón agrega una sola pieza, cada pieza y cada idioma tiene su modelo corrido y mostrado en el peldaño del concepto que ilustra, y la tabla pieza a escalón cubre todas las piezas de la implementación.

5. **Escribir y ejecutar el proyecto de ejemplo.** Un proyecto chico de un dominio concreto (si hay repo real, de **otro dominio** que el real: si es de inventario, el ejemplo es de turnos médicos), **en el lenguaje del stack**, con las herramientas que el stack ya usa. Dentro de `proyecto/`:
   - **La implementación**, pieza por pieza, para `avanzado.html`: programas completos que corren, con un ejemplo mínimo, uno típico y uno aplicado al dominio. Mínimo 2 fragmentos que se muestran.
   - **De 3 a 5 ejercicios de error**: al menos un **error** (da un resultado incorrecto), al menos una **mala práctica** (funciona pero cuesta), y el hallazgo real del paso 2 si lo hay. Cada uno se puede encontrar con lo que enseña `fundamentos.html` y `avanzado.html`.
   - **Los puntos de seguridad** del paso 3, reproducidos en archivos aparte (por ejemplo `proyecto/inseguro/`) con su corrección.
   - **Lo operativo** que se muestra: el test que protege cada riesgo, la consulta o el comando de medición y su salida.

   Ejecutar todo con la herramienta real y guardar la salida. Cada ejercicio y cada punto de seguridad se ejecuta dos veces: roto, para capturar el síntoma que la lección va a mostrar, y corregido. Si falta la herramienta, pedir permiso para instalarla; un bloque que no corre se reescribe o se saca. Hecho cuando cada archivo corrió, cada defecto tiene su síntoma capturado y su corrección ejecutada, y todo está en el libro con comando y versión.

6. **Diseñar la tarea.** Es opcional y entra solo si el contenido alcanza para una tarea útil. De una de estas clases: arreglar el hallazgo reproducido en el repo real, mejorar algo concreto, o refactorizar sin cambiar el comportamiento. Sin repo real, la tarea amplía el proyecto de ejemplo con una pieza nueva que cubre el mismo concepto. Tiene de 4 a 6 pasos, cada uno con un resultado que se puede comprobar, y una **comprobación final** exacta (un comando, un test, una observación reproducible). El lector trabaja en una rama nueva. La ayuda de cada paso tiene dos o tres niveles: manda a **releer** una sección con su enlace, hace una **pregunta** que lo lleve a mirar lo correcto, y como último recurso señala **dónde mirar** (`archivo:línea`). Ninguna ayuda lleva código de la solución.

   Resolver la tarea uno mismo (en una copia de `proyecto/` o del repo real, dentro de `fuentes/dev/`). Hecho cuando la comprobación está **red** en la copia sin tocar y **green** con la solución aplicada, la tarea se hace en menos de 30 minutos y cada ayuda deja pensar sin dar la respuesta. Si no alcanza, la sección `tarea` se omite.

7. **Dibujar los diagramas.** Un **flujo** y una **secuencia** como mínimo, en el concepto de `fundamentos.html`, con los nombres y datos del stack; más los que ayuden a leer el código y, en `avanzado.html`, los que la implementación necesite (despliegue, estados). **Siempre con `diagram-design`**: es obligatoria siempre que se pueda, y no se dibuja a mano un diagrama que ella puede hacer. Antes de dibujar, comprobar que está instalada (`~/.claude/skills/diagram-design`). Si no está, preguntar con `AskUserQuestion` si el usuario quiere instalarla y esperar la respuesta; solo si no quiere instalarla, o si la instalación falla, dibujar el SVG a mano con `role="img"` y un `<title>`, y decirlo en la entrega. El estilo es fijo y está en [`estilo-diagramas.md`](../learn:doc/estilo-diagramas.md): leerlo antes de dibujar; con él no se pregunta por el estilo. Invocarla para cada diagrama, correr su `scripts/self_check.py` y exportar con `scripts/export_svg.py --system-fonts` a `fuentes/dev/diagramas/` con el nombre `flujo-<qué>.svg` o `secuencia-<qué>.svg`. Las reglas de interfaz del usuario mandan sobre las de la skill de diagramas: sin "·", sin mayúsculas forzadas (los rótulos de operador como `alt` o `opt` van en minúscula) y sin `letter-spacing` en los textos. Convertir cada SVG a imagen y mirarla:

   ```bash
   uv run --with pymupdf python -c "import pymupdf; pymupdf.open('d.svg')[0].get_pixmap(dpi=100).save('d.png')"
   ```

   Hecho cuando cada diagrama pasó su chequeo y en la imagen cada rótulo queda dentro de su forma y cada flecha llega a destino.

8. **Redactar** `fuentes/dev/fundamentos.fuente.html` copiando [`plantilla-fundamentos.html`](plantilla-fundamentos.html) y `fuentes/dev/avanzado.fuente.html` copiando [`plantilla-avanzado.html`](plantilla-avanzado.html), con los componentes de [`patrones.md`](patrones.md), completando cada `{{marcador}}` y cada comentario. En `avanzado`, **borrar entera** (sección y enlace del `nav`) cada sección opcional que no se use. Cada sección:

   **fundamentos.html**
   - **resumen**: qué sabrá hacer el lector al terminar, el mapa de las secciones, el tiempo y el enlace a `proyecto/README.md` con cómo prepararlo.
   - **concepto**: recorre la escalera en orden, aplicada al stack, y lleva los dos diagramas. Cada peldaño lleva su **modelo** (patrón *Un modelo resuelto*) justo después del párrafo que explica la pieza que el modelo muestra, con una nota por línea que señala el idioma y su porqué; si el peldaño trae un diagrama, el modelo va junto a él. Cada peldaño termina con un enlace al escalón que lo practica. Explicar un término es decir qué es, para qué sirve, cómo funciona en el stack y qué se rompe sin él. Un nombre propio llega después de un párrafo que dice qué es y por qué se usa acá.
   - **practica**: abre con la tabla pieza a escalón. Cada escalón abre con un enlace a su modelo en el concepto (`#modelo-N`) y dice su clase (ejecutar, completar o escribir), qué pieza agrega, qué hacer y el comando de comprobación, solo el comando, sin la salida roja. No lleva código. Termina con la frase que dice qué piezas ya tiene el lector.
   - **fuentes**: cada fuente con su enlace y una tabla de lo que se ejecutó, con comando, versión y resultado.

   **avanzado.html**
   - **resumen**: qué se construye y el mínimo del concepto en un párrafo, para que la página se entienda sola; el mapa de las secciones y el tiempo.
   - **implementacion**: el proyecto de ejemplo pieza por pieza, con el programa, qué observar al correrlo, y la nota de qué cambia al llevarlo a otro dominio.
   - **codigo-real** (opcional): cada fragmento abre con la línea `Piezas que usa`; después va una pregunta de lectura antes de la explicación, y la explicación (línea por línea donde haga falta) queda en un `<details>`. El lector lee primero y se compara después.
   - **bugs**: los ejercicios del paso 5. La respuesta nombra el tipo, la línea, el síntoma capturado, el porqué con su fuente y qué conviene releer.
   - **seguridad** (opcional): los puntos del paso 5, cada uno con su fuente, su síntoma reproducido, su defensa y hasta dónde llega.
   - **operacion**: mantenimiento (versiones, cambios del proveedor, qué revisar y cada cuánto), testing (qué se prueba y qué tests protegen cada riesgo), medición, seguimiento y trazabilidad (qué medir, con qué consulta o comando, qué registrar).
   - **limites**: lo que hay debajo, los límites con sus números, los modos de falla, qué no cubre lo que se hizo y cuándo no alcanza. Es la sección donde la lección dice en qué punto hay que decidir con otro material.
   - **tarea** (opcional): la del paso 6.
   - **fuentes**: igual que en fundamentos.

   El código y los diagramas entran con las líneas `@@real:…@@`, `@@ejemplo:…@@` y `@@svg:…@@`; se copian de los archivos, nunca se tipean. Las dos páginas no se enlazan entre sí. Hecho cuando cada peldaño de la escalera está en una de las dos páginas y cada dato concreto tiene su fila en el libro.

9. **Editar.** Invocar `humanizer:humanizer` sobre **cada texto** de ambos `.fuente.html`: resumen, explicaciones, preguntas, respuestas, pasos y ayudas. Quedan intactos las etiquetas, los ids, las líneas `@@…@@`, los comandos, el código en línea y los enlaces. Revisar cada cambio contra el original: ningún dato cambia de sentido, ninguna salvedad se pierde, ninguna ayuda se vuelve una solución. Hecho cuando todos los textos pasaron y el libro sigue siendo cierto.

10. **Armar y comprobar** cada página:

    ```bash
    uv run --no-project --with pygments python ~/.claude/skills/learn:dev/scripts/leccion.py armar fuentes/dev/fundamentos.fuente.html fundamentos.html --ejemplo proyecto --diagramas fuentes/dev/diagramas
    uv run --no-project --with pygments python ~/.claude/skills/learn:dev/scripts/leccion.py armar fuentes/dev/avanzado.fuente.html avanzado.html --ejemplo proyecto --diagramas fuentes/dev/diagramas [--real <raiz del repo real>]
    uv run --no-project --with pygments python ~/.claude/skills/learn:dev/scripts/leccion.py comprobar fundamentos.html --pagina fundamentos
    uv run --no-project --with pygments python ~/.claude/skills/learn:dev/scripts/leccion.py comprobar avanzado.html --pagina avanzado
    ```

    El script revisa las secciones, los marcadores, las anclas, que cada página sea un solo archivo y que no se enlacen entre sí, los diagramas, las reglas de interfaz (sin "·", sin mayúsculas forzadas, sin rayas largas), la práctica, los ejercicios, la tarea si la hay y los enlaces. Después, leer cada página armada oración por oración: **cada afirmación de hecho tiene su fila en el libro**; la que no la tiene se verifica o se borra, y la que el dueño no sostiene del todo se escribe con la certeza que sí sostiene. Si hay un navegador, abrir cada archivo y mirar que se vea bien en ancho de escritorio y de teléfono. Hecho cuando el script termina sin problemas en las dos páginas y no quedó afirmación sin dueño.

11. **Guardar y entregar.** Copiar `fundamentos.html`, `avanzado.html` y `CONTEXT.md` (si hay) a `~/.claude/skills/learn:dev/memoria/<tema>/`, junto al `verificacion.md`. No duplicar `proyecto/`. Sumar a `memoria/INDEX.md` una línea `- [<tema>](<tema>/fundamentos.html): stack, fecha, nivel, ruta del destino con proyecto/, una frase de qué cubre`. Informar las rutas y `xdg-open <ruta>`, qué corrió en el proyecto y con qué versión, los ejercicios, los puntos de seguridad, la tarea con su comprobación si la hay, **las secciones omitidas y por qué**, los datos que se sacaron por no tener dueño, y, si hubo repo real, el commit con el que se escribió la lección, para saber cuándo quedó vieja.
