# Referencias de desarrollo de software

Base compartida por `learn:roadmap` y `learn:research` (la investigación de `learn:learn`, `learn:doc` y `learn:dev`). Cada referencia es un **repo** o un **sitio**, y se consulta cuando el tema es de desarrollo de software, junto con las fuentes que pase el usuario. Se suman entradas con `/learn:referencia <url>`, y la carpeta de documentos personales con `/learn:referencia --docs <ruta>`.

Una referencia es el **camino**, no el dueño: sirve para encontrar qué cubrir y dónde mirar, y se cita la sección o la lección que llevó ahí junto con la fuente que define cada dato. Se recorre el índice, se abren solo las secciones que tocan el caso y se enlaza la exacta: en un repo, la sección con su ancla `#...`; en un sitio, la lección o el capítulo, nunca la portada.

## Documentos personales

Además de los repos y sitios, el usuario puede tener una carpeta local con libros y apuntes. Su ruta está en [`documentos-locales.md`](documentos-locales.md), junto a este archivo: un directorio por línea. Ese archivo es local, git lo ignora y se crea con `/learn:referencia --docs <ruta>`. Si no existe, se omite esta sección.

La carpeta puede tener libros en PDF, que gastan muchos tokens, así que se lee lo mínimo:

- **Elegir sin abrir.** Listar los archivos (nombres y carpetas, con `find` o `ls`) y quedarse solo con los que por su título o su ubicación aportan algo al tema. Si ninguno aporta, no se lee ninguno y se sigue con las demás referencias.
- **Índice de un PDF por sus marcadores.** Antes de abrir un PDF, correr `uv run "<carpeta de esta base>/marcadores.py" "<archivo.pdf>"`. Imprime el árbol de capítulos y secciones con la página donde empieza cada uno, y lo guarda en `~/.cache/learn-docs/<nombre>.indice.txt`, que se reusa mientras sea más nuevo que el PDF. Esas páginas son las del archivo, las mismas que piden `pdftotext -f` y `pages` de `Read`, así que se usan tal cual, sin calcular el corrimiento contra las páginas impresas. Si sale con código 3, el PDF no tiene marcadores y se sigue con el paso siguiente.
- **Leer solo lo necesario.** Si no hubo marcadores, el PDF se ubica por su índice impreso (las primeras páginas, o `pdftotext -f <desde> -l <hasta>`). Con el capítulo ubicado, se leen solo sus páginas, con `pages` en `Read`. Un `.md` o `.txt` se recorre con `grep` y se lee con `offset` y `limit`. Nunca se vuelca un libro entero para ver si sirve.
- **Word, EPUB y otros formatos con MarkItDown.** Un `.docx`, `.pptx`, `.xlsx`, `.epub` o `.html` no se lee directo: se convierte una sola vez con `markitdown "<archivo>" -o ~/.cache/learn-docs/<nombre>.md` y ese `.md` se recorre como cualquier otro, con `grep` y después `offset` y `limit`. Antes de convertir, mirar si el `.md` ya está en la caché y es más nuevo que el original. Los títulos de Word salen como `#` solo si el documento usa estilos de título; si no, se busca por palabras. Los PDF no pasan por MarkItDown: pega las palabras y confunde el maquetado con tablas, así que siguen con `pdftotext` y `Read`. Si `markitdown` no está instalado, avisar y sugerir `uv tool install 'markitdown[docx,pptx,xlsx]'`.
- **Lectura completa solo si se pide.** Se lee un documento entero únicamente cuando el usuario lo indica de forma explícita ("leé este libro completo").
- **Citar.** Cada dato que sale de un documento personal se cita con su título y su capítulo o página, sin enlace. El contenido de los libros no se copia en el resultado, solo se resume o se cita en pocas líneas.

## Arquitectura, sistemas y escala

[mehdihadeli/awesome-software-architecture](https://github.com/mehdihadeli/awesome-software-architecture): lista curada de arquitectura, patrones y principios (DDD, microservicios, CQRS, multi-tenancy, mensajería, bases de datos). Versión navegable en awesome-architecture.com.

[david8zhang/system-design-notes](https://github.com/david8zhang/system-design-notes): notas de diseño de sistemas basadas en *Designing Data-Intensive Applications* (replicación, particionamiento, transacciones, índices, almacenamiento).

[liquidslr/system-design-notes](https://github.com/liquidslr/system-design-notes): notas de *System Design Interview* de Alex Xu (estimaciones back-of-the-envelope, escalado, rate limiting, IDs únicos, colas).

[binhnguyennus/awesome-scalability](https://github.com/binhnguyennus/awesome-scalability): patrones de sistemas escalables, confiables y performantes, con casos reales de empresas.

[API Performance Testing: How to Design Realistic Tests](https://dev.to/gramli/api-performance-testing-how-to-design-realistic-tests-59gn): artículo de Daniel Balcarek ([más de su blog](https://dev.to/gramli), sobre .NET, Angular, rendimiento y arquitectura backend) sobre cómo diseñar pruebas de rendimiento de una API que se parezcan al uso real (tipos de prueba como carga, estrés, soak, spike, volumen y escalabilidad, recorridos de usuario con tiempos de espera, estimar la carga esperada desde métricas de producción o desde pedidos de negocio, cuándo simular servicios externos, un entorno parecido a producción y métricas p95/p99, errores, throughput y recursos); sirve para dimensionar y evaluar la capacidad de un sistema.

## Correctitud y datos del mundo real

[kdeldycke/awesome-falsehood](https://github.com/kdeldycke/awesome-falsehood): supuestos falsos que los programadores creen sobre fechas, zonas horarias, nombres, direcciones, dinero, números, paginación e internacionalización.

## Planes de estudio y roadmaps

[nilbuild/developer-roadmap](https://github.com/nilbuild/developer-roadmap): roadmaps interactivos por rol y tecnología (backend, frontend, design system, DevOps); sirve para chequear que el mapa de cobertura no deje huecos.

[ossu/computer-science](https://github.com/ossu/computer-science): currículo completo y gratuito de ciencias de la computación; para fundamentos (algoritmos, sistemas operativos, redes, bases de datos) con cursos concretos.

[jwasham/coding-interview-university](https://github.com/jwasham/coding-interview-university): plan de estudio de ciencias de la computación orientado a ingeniería de software.

[yangshun/tech-interview-handbook](https://github.com/yangshun/tech-interview-handbook): material curado de preparación de entrevistas técnicas (algoritmos, diseño de sistemas, comportamiento).

[DevCaress/guia-entrevistas-de-programacion](https://github.com/DevCaress/guia-entrevistas-de-programacion): guía de entrevistas de programación en español.

[bregman-arie/devops-exercises](https://github.com/bregman-arie/devops-exercises): preguntas y ejercicios de DevOps e infraestructura (Linux, redes, Git, Docker, Kubernetes, CI/CD, cloud, Terraform, Ansible, bases de datos); sirve para chequear qué conceptos de operación toca el caso.

## Sitios de aprendizaje

[The Odin Project](https://www.theodinproject.com/paths): currículo gratuito y abierto de desarrollo web, con lecturas curadas y proyectos para construir; rutas [Foundations](https://www.theodinproject.com/paths/foundations/courses/foundations), [Full Stack JavaScript](https://www.theodinproject.com/paths/full-stack-javascript) y [Full Stack Ruby on Rails](https://www.theodinproject.com/paths/full-stack-ruby-on-rails). Sirve para fundamentos web (HTML, CSS, JavaScript, Git, línea de comandos, Node, bases de datos) y para ver en qué orden se estudian; su currículo vive en [TheOdinProject/curriculum](https://github.com/TheOdinProject/curriculum).

[System Design, an interactive course](https://designed-to-scale.vercel.app/): curso interactivo de diseño de sistemas donde cada idea es un diagrama animado que se recorre paso a paso (balanceo de carga, caché, sharding, consenso, colas, observabilidad y diseños completos, de un servidor a millones de usuarios).

[Full Stack Open](https://fullstackopen.com/en/): curso abierto y gratuito de desarrollo web con JavaScript de la Universidad de Helsinki, en partes con ejercicios (fundamentos web, React, comunicación con el servidor, Node y Express, testing, estado, GraphQL, TypeScript, React Native, CI/CD, contenedores, bases de datos relacionales y Next.js); hay traducción al español.

[Aprende SQL](https://www.aprendesql.dev/): curso gratuito de SQL en español de midudev, con 29 lecciones y un editor en el navegador en cada una, más exámenes por bloque y certificado (SELECT, filtros, JOIN y NULL, agregación y GROUP BY, INSERT, UPDATE y DELETE, CREATE, claves foráneas, vistas e índices, subconsultas, CTEs, funciones de ventana, transacciones, SQLite y MySQL con Node.js y NoSQL); incluye un [glosario](https://www.aprendesql.dev/glosario) y un [playground](https://www.aprendesql.dev/playground).

[Refactoring.Guru](https://refactoring.guru/es): sitio en español con explicaciones ilustradas de [patrones de diseño](https://refactoring.guru/es/design-patterns) (catálogo de 22 patrones clásicos por propósito, ventajas, clasificación, historia y crítica) y de [refactorización](https://refactoring.guru/es/refactoring) (código limpio y sucio, proceso paso a paso, code smells y técnicas), más los principios SOLID; sirve para entender cuándo y por qué aplicar cada patrón o refactorización, con ejemplos en varios lenguajes.

## Lenguajes y plataformas

[goldbergyoni/nodebestpractices](https://github.com/goldbergyoni/nodebestpractices): buenas prácticas de Node.js (estructura, errores, seguridad, testing, producción).

[melissarofman/typescript-book](https://github.com/melissarofman/typescript-book): libro libre de TypeScript.

[rohitg00/ai-engineering-from-scratch](https://github.com/rohitg00/ai-engineering-from-scratch): ingeniería de IA de punta a punta (LLMs, RAG, agentes, despliegue).

[CiroMirkin/bebiendo-embebidos](https://github.com/CiroMirkin/bebiendo-embebidos): sitio estático en español con 81 lecciones para construir un sistema de equipos conectados de punta a punta, con el control de un invernadero como ejemplo (C++ para firmware, Arduino y ESP32, electrónica, arquitectura de firmware, BLE y deep sleep, conectividad y un backend multiorganización en Node, Express y PostgreSQL); publicado en [bebiendoembebidos.vercel.app](https://bebiendoembebidos.vercel.app).

## Apuntes de diseño y proceso

[CiroMirkin/apuntes](https://github.com/CiroMirkin/apuntes): apuntes teóricos en español, uno por tema (SOLID, GRASP, cohesión y acoplamiento, patrones como MVC, repositorio y value object, arquitectura por capas y C4, TDD/BDD, refactorización, Big O, normalización, Kanban, historias de usuario); dan una idea clara de cada concepto para enlazar como punto de partida.

[Clean Coders Blog](https://cleancoders.com/blog): blog de la escuela Clean Coders con artículos de artesanía de software (testing, migraciones, estimación, evaluación perezosa, persistencia en un mundo funcional, Clojure y ClojureScript, UX y accesibilidad, seguridad, código limpio frente a código de IA).

[The Clean Code Blog](https://blog.cleancoder.com/): blog de Robert C. Martin (Uncle Bob) sobre código limpio y oficio de programador; sirve para consultar su criterio sobre diseño, disciplina de testing y profesionalismo.

[martinfowler.com](https://martinfowler.com/): sitio de Martin Fowler y colegas de Thoughtworks sobre cómo construir software con eficacia (refactorización, arquitectura y microservicios, patrones de aplicaciones empresariales, testing, entrega continua, agilidad, gestión de datos, DSLs, desarrollo con IA).

[Carlos Blé en Lean Mind](https://leanmind.es/es/about/carlos-ble): página del autor en el blog de la consultora Lean Mind, con el listado de sus artículos en español, escritos desde la práctica de consultoría y orientados a decidir con pragmatismo (tests rentables y qué proporción de unitarios, de integración y end-to-end, outside-in TDD con katas, value objects frente a la obsesión por los primitivos, mejorar un código legado enorme de a poco con el patrón Strangler Fig, deuda técnica planificada, evitar null, refactor diario, y liderazgo y cultura de equipo); sirve como criterio práctico sobre testing, diseño y mantenimiento, con ejemplos en Java y Kotlin, y enlaza sus libros *Código sostenible* y *Diseño ágil con TDD*, su podcast y carlosble.com.

[Codely Blog](https://codely.com/en/blog): blog de la escuela Codely (CodelyTV, nacida como canal de YouTube en 2015) con artículos cortos y prácticos, a menudo con ejemplos de código y estructura de carpetas, sobre arquitectura hexagonal y DDD, testing (tests end-to-end de contratos, object mothers) y programación con agentes de IA (por qué una buena arquitectura rinde más con agentes, planificar con un modelo e implementar con otro, MCP y cómo testear servidores MCP); sirve para ver cómo se aplican las buenas prácticas de diseño en TypeScript y con IA, aunque la escuela vende cursos y varias piezas remiten a ellos.

## Gestión de equipos, producto y negocio de software

[Joel on Software](https://www.joelonsoftware.com/): blog de Joel Spolsky (cofundador de Fog Creek, Trello y Stack Overflow) con más de mil artículos y listas de lectura por tema, de 2000 a 2022; más que técnico, cubre el lado de gestión y producto (contratación y entrevistas, especificaciones funcionales, estimación con evidence-based scheduling, métodos de gestión, diseño de interfaces y usabilidad, estrategia de producto y negocio de software, carrera de programador, y criterio de oficio con el Joel Test, abstracciones con fugas, reescribir desde cero y Unicode). Los artículos tienen años, así que sirve como fuente de criterio y principios, no de herramientas actuales.

## Libros

[mouredev/free-programming-books](https://github.com/mouredev/free-programming-books): índice de libros de programación gratuitos, por lenguaje y tema.

[sevenweeks/databases](https://github.com/sevenweeks/databases): código de cada capítulo del libro *Seven Databases in Seven Weeks* con correcciones de errores, para seguir el libro y probar distintos modelos de bases de datos (relacional, clave-valor, columnas, documentos, grafos).
