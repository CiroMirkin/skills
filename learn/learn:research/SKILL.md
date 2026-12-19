---
name: learn:research
description: Investiga un tema en fuentes primarias y deja la investigación en disco (fuentes/research/), sin escribir ningún doc, lista para que learn:doc, learn:dev o learn:learn la usen en otra sesión. Con --hyper investiga con hyperresearch, más profundo y lento. Usar con /learn:research <tema>, cuando el usuario quiera investigar un tema ahora y dejar el material de estudio para después, o cuando otra skill de learn necesite su investigación.
---

# Research

El resultado es una **investigación reutilizable**: tres archivos en `fuentes/research/` y un `CONTEXT.md` que dice de qué tratan. La va a leer otra sesión, que no vio las fuentes ni esta conversación, así que cada nota lleva el dato completo y su enlace: alcanza para escribir sin volver a abrir la fuente.

Cada dato concreto (un límite, un valor por defecto, un umbral) tiene un **dueño**: la fuente que lo define, en la versión que corresponde, enlazada a la sección exacta.

Se usa de dos formas:

- **Directa**: la pide el usuario. Se hacen todos los pasos y termina en la entrega; el material de estudio se genera cuando el usuario lo pida.
- **Desde otra skill** (`learn:learn`, `learn:doc`, `learn:dev`): trae el destino y un **encargo**, lo que esa skill necesita además de lo común. Se hacen los pasos 2 y 3 y se sigue, en el mismo turno, con el paso siguiente de la skill que llamó.

## Con qué investigar

- **Normal** (por defecto): el paso 3 de acá.
- **hyperresearch**: solo si el usuario pasa `--hyper` o lo nombra, y solo en el uso directo, porque corre en otra sesión y tarda entre media hora y varias horas. Después del paso 1, seguir [`hyperresearch.md`](hyperresearch.md).

## Pasos

1. **Leer el pedido.** Sacar el tema, el stack con sus versiones si el usuario lo nombra (nunca se infiere del directorio actual), las fuentes del usuario y las preguntas que quiera responder. Si el tema admite dos lecturas que llevan a investigaciones distintas, preguntar con `AskUserQuestion` cuál es. El nivel del lector no se pregunta acá: lo mide la skill que escriba el material.

   El destino es el directorio actual si ya tiene un `CONTEXT.md` del mismo tema; si no, `./<tema>/` (en minúsculas y con guiones), salvo que el usuario nombre otro. Escribir ahí `CONTEXT.md`; si ya existe, sumar solo las líneas que falten:

   ```markdown
   # Contexto
   - tema: transacciones
   - idioma: español
   - stack: Prisma 6.2, PostgreSQL 16 (una tecnología con su versión por línea; sin stack, se omite)
   - preguntas: lo que el usuario quiere responder (opcional)
   - fuentes del usuario: enlaces o rutas (opcional)
   ```

   Si falta la versión de una tecnología, buscar la última estable y anotarla. Hecho cuando `CONTEXT.md` refleja el pedido.

2. **Ver qué falta.** Si hay un informe en `fuentes/hyperresearch/research/notes/` que `fuentes.md` no registra como pasado, pasarlo primero con la sección 2 de [`hyperresearch.md`](hyperresearch.md). Si `fuentes/research/` ya existe, leerla entera y listar lo que no cubre: secciones de `notas.md` sin tratar, preguntas sin responder, puntos del encargo y datos atados a una versión distinta de la de `CONTEXT.md`. Lo marcado "sin información" ya se buscó y cuenta como cubierto, salvo que el encargo pida algo más específico. Si no falta nada, la investigación está hecha: saltear el paso 3. Hecho cuando está la lista de lo que falta (sin investigación previa, es todo).

3. **Investigar** lo que falta. Con TinyFish (`search`, `fetch_content`) si está, y si no con `WebSearch` y `WebFetch`. Reunir, en este orden:
   - las fuentes del usuario;
   - las **referencias** de [`learn:referencias-base`](../learn:referencias-base/referencias.md) que tocan el tema, incluidos los documentos personales, con la regla de lectura de esa base;
   - las skills del tema, en `.claude/skills` del proyecto o las globales, que aportan criterio pero no se citan como fuente;
   - fuentes propias, buscadas siempre aunque las del usuario parezcan alcanzar: documentación oficial, specs, libros y artículos de referencia y, con stack, la documentación de cada tecnología en su versión. Un artículo secundario entra solo si explica algo que la fuente primaria no explica.

   Escribir en `fuentes/research/`, a medida que se lee:
   - `fuentes.md`: cada fuente con su enlace, qué es, versión, fecha de consulta y qué dato respalda. Una fuente del usuario que no sirvió se anota como "no aportó", con el motivo.
   - `escalera.md`: la **escalera**, los conceptos ordenados por dependencia, desde lo que entiende quien recién llega hasta los límites, los modos de falla y las alternativas. Cada peldaño dice qué es, para qué sirve, cómo funciona, qué se rompe sin él y quién es su dueño.
   - `notas.md`: una sección por aspecto. Siempre: alternativas y cuándo conviene cada una, señales de que hace falta y de que es pronto, errores comunes y sobre-ingeniería, qué medir y con qué umbrales publicados, y cómo se prueba. Con stack, además: el idioma recomendado de cada tecnología, qué cambia entre versiones, los límites y los riesgos de seguridad documentados. Más una por cada pregunta del usuario y cada punto del encargo.

   Un aspecto sin fuente que lo respalde se anota como "sin información". Hecho cuando cada peldaño y cada dato concreto tiene su dueño, cada sección de `notas.md` está respondida o marcada "sin información", cada fuente del usuario figura en `fuentes.md`, y al menos una fuente propia sostiene algo.

   **Fuente que no se puede leer.** Si una fuente del usuario, o una importante (la que es dueña de un dato que la investigación necesita: documentación oficial, spec, una referencia de la base), no se puede abrir ni leer (error, bloqueo, login, archivo ilegible), frenar la investigación y pedir la intervención del usuario con `AskUserQuestion`: qué fuente falló, con qué error, y las salidas posibles (pegar el contenido, pasar el archivo o una ruta local, dar acceso, o descartarla). No avanzar hasta que la fuente se lea o el usuario la descarte: no se reemplaza por otra en silencio ni se anota como "no aportó". Una fuente descartada se anota como "descartada por el usuario" en `fuentes.md`.

4. **Entregar.** Solo en el uso directo. Informar en la conversación:
   - la ruta de la investigación;
   - lo principal que se encontró, en pocas líneas, y la respuesta a cada pregunta del usuario con su enlace;
   - lo que quedó sin información y las fuentes descartadas o que no aportaron;
   - cómo seguir cuando quiera, desde esa carpeta: `/learn:doc` para el estudio teórico, `/learn:dev` para la práctica (pide un stack) o `/learn:learn` para los dos. Ninguna vuelve a investigar lo que ya está.
