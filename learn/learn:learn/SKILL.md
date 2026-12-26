---
name: learn:learn
description: Punto de entrada de aprendizaje. Mide el nivel del usuario, investiga el tema una sola vez y genera un repo de estudio completo, con un doc teórico por concepto para decidir (learn:doc) y, si el pedido trae un stack, dos HTML prácticos más un proyecto ejecutable (learn:dev). Usar con /learn <tema> cuando el usuario quiera aprender un tema a fondo, con teoría y práctica.
---

# Learn

Orquesta tres skills que **funcionan solas** y se potencian juntas:

- `learn:research` investiga el tema y deja `fuentes/research/`. Sirve también para investigar ahora y generar el estudio otro día.
- `learn:doc` divide el tema en conceptos y escribe un doc aislado por cada uno (`01-<concepto>.md`), el estudio teórico para **decidir** (qué es, cuándo conviene, alternativas, cómo medir, un escenario de decisión). No depende de un stack.
- `learn:dev` escribe `fundamentos.html`, `avanzado.html` y `proyecto/`, el estudio práctico para **implementar** en un stack concreto.

Esta skill no escribe contenido de estudio: mide al lector, deja el contexto en disco y llama a las otras, con la investigación hecha **una vez**. Cada una puede llamarse por separado y genera solo lo suyo; `learn:doc` y `learn:dev` no se conocen entre sí, solo leen la misma convención de carpeta (`CONTEXT.md` y `fuentes/research/`).

**Sin stack, solo `doc`.** `dev` se centra en la práctica y en la implementación, así que sin un stack especificado no tiene qué enseñar: `/learn transacciones` genera solo los docs; `/learn transacciones en Postgres con Prisma` genera todo. El stack se toma del pedido, de lo que el usuario responda, del `--stack` o del `CONTEXT.md` que ya esté en el destino; nunca se infiere del directorio actual. Lo mismo vale para el repo real: solo se usa si el usuario lo nombra o lo enlaza.

Todos los diagramas se hacen con la skill `diagram-design`; si no está instalada, se pregunta con `AskUserQuestion` si se quiere instalar (lo aplican `learn:dev` y `learn:doc`). Van en blanco, negro y gris, con el estilo de [`estilo-diagramas.md`](../learn:doc/estilo-diagramas.md).

El contenido tiene que ser útil: sin ruido ni relleno. Lo que no se encuentre se informa y se omite, también acá.

## El repo que resulta

```text
<tema>/
  CONTEXT.md           lo escribe esta skill
  fuentes/research/    learn:research (la investigación común)
  fuentes/doc/         lo intermedio de learn:doc
  fuentes/dev/         lo intermedio de learn:dev
  01-<concepto>.md     learn:doc (uno por concepto; el número es el orden recomendado)
  02-<concepto>.md
  fundamentos.html     learn:dev
  avanzado.html        learn:dev
  proyecto/            learn:dev
```

Sin stack no hay `fundamentos.html`, `avanzado.html`, `proyecto/` ni `fuentes/dev/`.

## Pasos

1. **Leer el pedido.** Sacar el tema, el stack con las versiones que el usuario nombre (una tecnología por línea), el repo real si lo menciona, las fuentes del usuario y el destino. Con stack en el pedido, el alcance es `doc` y `dev`; sin stack, solo `doc`. Si el pedido es ambiguo (por ejemplo, "transacciones con mi proyecto"), preguntar con `AskUserQuestion` qué stack usar antes de seguir. Destino: el directorio actual si ya tiene un `CONTEXT.md` del mismo tema; si no, `./<tema>/` (en minúsculas y con guiones), salvo que el usuario nombre otro. Si el destino ya existe, leer su `CONTEXT.md`. Con solo la investigación hecha (un `/learn:research` anterior), seguir con el paso 2. Con material ya generado, ofrecer con `AskUserQuestion` rehacer solo una parte (por ejemplo, solo los docs, o los conceptos pendientes de `fuentes/doc/conceptos.md`) o todo, para no pisar trabajo.

2. **Medir al lector.** Preguntar con `AskUserQuestion` cuánto sabe el usuario del tema y de cada tecnología de la que depende, **de 1 a 5 ejes según el tema** (la herramienta admite hasta 4 preguntas por llamada: usar dos llamadas si hacen falta 5). Con stack, un eje por tecnología y uno por el concepto; sin stack, los ejes son las áreas de las que depende el tema. Cada eje ofrece **tres niveles, cada uno con un ejemplo de lo que esa persona sabe hacer**, para que pueda dimensionarse:

   - Transacciones, nivel 1: "nunca oí hablar de ellas". Nivel 2: "sé que agrupan operaciones y las usé con `BEGIN` y `COMMIT`". Nivel 3: "elegí niveles de aislamiento y resolví un deadlock".

   Las dos skills usan este nivel como piso: lo que cae por encima se explica completo, lo que cae por debajo se nombra.

3. **Escribir `CONTEXT.md`** en el destino (si ya existe, sumar las líneas que falten, como `niveles`), con este formato (las dos skills lo leen y no repiten el cuestionario):

   ```markdown
   # Contexto
   - tema: transacciones
   - idioma: español
   - stack: Prisma 6.2, PostgreSQL 16, Node 22 (una tecnología con su versión por línea; sin stack, se omite la línea)
   - niveles: transacciones 2 (las usé con BEGIN y COMMIT), Prisma 1, PostgreSQL 3
   - caso: un sistema chico donde el tema importe (opcional)
   - repo real: /ruta/al/repo (opcional, solo si el usuario lo enlazó)
   - fuentes del usuario: enlaces o rutas (opcional)
   ```

   Si falta la versión de una tecnología del stack, buscar la última estable con TinyFish y anotarla. Hecho cuando el archivo existe y refleja las respuestas.

4. **Investigar una sola vez.** Invocar `learn:research` con la herramienta `Skill`, con el destino y sin encargo extra: escribe `fuentes/research/` o completa la que ya haya. Las skills hijas completan lo que les falte según su propósito. Hecho cuando `learn:research` cumplió el criterio de su paso 3.

5. **Generar las partes.** Invocar con la herramienta `Skill`, una después de la otra, **desde el destino** para que encuentren `CONTEXT.md` y `fuentes/research/`: primero `learn:dev` (si hay stack), porque es la que puede frenarse por falta de herramientas (Docker, Node), y después `learn:doc`. Cada una hace sus pasos completos y entrega lo suyo. Si una falla o queda a medias, informarlo y entregar la otra igual; no escribir en su lugar. No editar lo que generan.

6. **Entregar.** Mostrar el árbol del repo, qué skill escribió cada archivo, el nivel del lector, **las secciones que cada skill omitió por falta de información**, y cómo abrir los resultados (`xdg-open fundamentos.html`, los docs en el orden de su número). Si faltó el stack, decir que se generaron solo los docs y que `/learn:dev` puede sumar la práctica cuando el usuario elija uno.
