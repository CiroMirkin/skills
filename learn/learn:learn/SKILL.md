---
name: learn:learn
description: Punto de entrada de aprendizaje. Mide el nivel del usuario, investiga el tema una sola vez y genera un repo de estudio completo, con un doc.md teórico para decidir (learn:doc) y, si el pedido trae un stack, dos HTML prácticos más un proyecto ejecutable (learn:dev). Usar con /learn <tema> cuando el usuario quiera aprender un tema a fondo, con teoría y práctica.
---

# Learn

Orquesta dos skills que **funcionan solas** y se potencian juntas:

- `learn:doc` escribe `doc.md`, el estudio teórico para **decidir** (qué es, cuándo conviene, alternativas, cómo medir, escenarios de decisión). No depende de un stack.
- `learn:dev` escribe `fundamentos.html`, `avanzado.html` y `proyecto/`, el estudio práctico para **implementar** en un stack concreto.

Esta skill no escribe contenido de estudio: mide al lector, investiga **una vez**, deja el contexto en disco y llama a las otras. Cada una puede llamarse por separado y genera solo lo suyo; ninguna conoce a la otra, solo leen la misma convención de carpeta (`CONTEXT.md` y `fuentes/research/`).

**Sin stack, solo `doc`.** `dev` se centra en la práctica y en la implementación, así que sin un stack especificado no tiene qué enseñar: `/learn transacciones` genera solo `doc.md`; `/learn transacciones en Postgres con Prisma` genera todo. El stack se toma del pedido, de lo que el usuario responda o del `--stack`; nunca se infiere del directorio actual. Lo mismo vale para el repo real: solo se usa si el usuario lo nombra o lo enlaza.

Todos los diagramas se hacen con la skill `diagram-design`; si no está instalada, se pregunta con `AskUserQuestion` si se quiere instalar (lo aplican `learn:dev` y `learn:doc`). Van en blanco, negro y gris, con el estilo de [`estilo-diagramas.md`](../learn:doc/estilo-diagramas.md).

El contenido tiene que ser útil: sin ruido ni relleno. Lo que no se encuentre se informa y se omite, también acá.

## El repo que resulta

```text
<tema>/
  CONTEXT.md           lo escribe esta skill
  fuentes/research/    lo escribe esta skill (la investigación común)
  fuentes/doc/         lo intermedio de learn:doc
  fuentes/dev/         lo intermedio de learn:dev
  doc.md               learn:doc
  fundamentos.html     learn:dev
  avanzado.html        learn:dev
  proyecto/            learn:dev
```

Sin stack no hay `fundamentos.html`, `avanzado.html`, `proyecto/` ni `fuentes/dev/`.

## Pasos

1. **Leer el pedido.** Sacar el tema, el stack con las versiones que el usuario nombre (una tecnología por línea), el repo real si lo menciona, las fuentes del usuario y el destino. Con stack en el pedido, el alcance es `doc` y `dev`; sin stack, solo `doc`. Si el pedido es ambiguo (por ejemplo, "transacciones con mi proyecto"), preguntar con `AskUserQuestion` qué stack usar antes de seguir. Destino: `./<tema>/` (en minúsculas y con guiones) del directorio actual, salvo que el usuario nombre otro. Si el destino ya existe, leer su `CONTEXT.md` y ofrecer con `AskUserQuestion` rehacer solo una parte (por ejemplo, solo `doc.md`) o todo, para no pisar trabajo.

2. **Medir al lector.** Preguntar con `AskUserQuestion` cuánto sabe el usuario del tema y de cada tecnología de la que depende, **de 1 a 5 ejes según el tema** (la herramienta admite hasta 4 preguntas por llamada: usar dos llamadas si hacen falta 5). Con stack, un eje por tecnología y uno por el concepto; sin stack, los ejes son las áreas de las que depende el tema. Cada eje ofrece **tres niveles, cada uno con un ejemplo de lo que esa persona sabe hacer**, para que pueda dimensionarse:

   - Transacciones, nivel 1: "nunca oí hablar de ellas". Nivel 2: "sé que agrupan operaciones y las usé con `BEGIN` y `COMMIT`". Nivel 3: "elegí niveles de aislamiento y resolví un deadlock".

   Las dos skills usan este nivel como piso: lo que cae por encima se explica completo, lo que cae por debajo se nombra.

3. **Escribir `CONTEXT.md`** en el destino, con este formato (las dos skills lo leen y no repiten el cuestionario):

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

4. **Investigar una sola vez.** Con TinyFish (`search`, `fetch_content`) si está, y si no con `WebSearch` y `WebFetch`. Reunir, en este orden: las fuentes del usuario; las **referencias** de [`learn:referencias-base`](../learn:referencias-base/referencias.md) que tocan el tema, incluidos los documentos personales que aporten algo (se leen solo las partes necesarias, según esa base); y fuentes propias, buscadas siempre: documentación oficial, specs, libros y artículos de referencia, y la documentación de cada tecnología del stack en su versión. Un artículo secundario entra solo si explica algo que la fuente primaria no explica. Llevar cada dato concreto hasta su **dueño** (la fuente que lo define, enlazada a la sección exacta) y escribir en `fuentes/research/`:

   - `fuentes.md`: cada fuente con su enlace, qué es, versión y qué dato respalda;
   - `escalera.md`: los conceptos ordenados por dependencia, desde lo que entiende quien recién llega hasta los límites y modos de falla;
   - `notas.md`: alternativas y cuándo conviene cada una, señales de que hace falta y de que es pronto, errores comunes, qué medir con qué umbrales, cómo se prueba y, con stack, el idioma recomendado de cada tecnología, los límites y los riesgos de seguridad documentados.

   Anotar como "sin información" lo que no se encuentre, sin forzarlo. Las skills hijas completan lo que les falte según su propósito. Hecho cuando cada peldaño de la escalera tiene su dueño y ninguna sección quedó rellena sin fuente.

   **Fuente que no se puede leer.** Si una fuente del usuario, o una importante (la que es dueña de un dato que el estudio necesita: documentación oficial, spec, una referencia de la base), no se puede abrir ni leer (error, bloqueo, login, archivo ilegible), frenar la investigación y pedir la intervención del usuario con `AskUserQuestion`: qué fuente falló, con qué error, y las salidas posibles (pegar el contenido, pasar el archivo o una ruta local, dar acceso, o descartarla). No avanzar hasta que la fuente se lea o el usuario la descarte: no se reemplaza por otra en silencio ni se anota como "no aportó". Una fuente descartada se anota como "descartada por el usuario" en `fuentes.md`.

5. **Generar las partes.** Invocar con la herramienta `Skill`, una después de la otra, **desde el destino** para que encuentren `CONTEXT.md` y `fuentes/research/`: primero `learn:dev` (si hay stack), porque es la que puede frenarse por falta de herramientas (Docker, Node), y después `learn:doc`. Cada una hace sus pasos completos y entrega lo suyo. Si una falla o queda a medias, informarlo y entregar la otra igual; no escribir en su lugar. No editar lo que generan.

6. **Entregar.** Mostrar el árbol del repo, qué skill escribió cada archivo, el nivel del lector, **las secciones que cada skill omitió por falta de información**, y cómo abrir los resultados (`xdg-open fundamentos.html`, `doc.md`). Si faltó el stack, decir que se generó solo `doc.md` y que `/learn:dev` puede sumar la práctica cuando el usuario elija uno.
