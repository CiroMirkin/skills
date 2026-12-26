<div align="center">

# tool-skills

*Skills para Claude Code que resuelven tareas concretas: de documentar un repo a escribir un A3.*

[![Licencia MIT](https://img.shields.io/badge/licencia-MIT-blue?style=flat-square)](LICENSE)

[Skills](#skills) • [Instalación](#instalación) • [Uso](#uso) • [Cómo funciona](#cómo-funciona)

</div>

Diecinueve skills en español, repartidas en tres carpetas (`learn`, `code` y `tools`; el prefijo de cada skill es el nombre de su carpeta), cada una con sus pasos y su criterio de terminado, para que Claude Code siga el mismo proceso en cada corrida. Son para quien usa Claude Code y quiere instalarlas todas o solo las que le sirvan.

## Skills

| Skill | Qué hace |
|---|---|
| `tools:a3` | **(En etapa de prueba)** Escribe un A3 al estilo Toyota: el problema, su causa, la contramedida, el plan y el seguimiento en una página, como alternativa corta a un spec. |
| `code:test-audit` | **(En etapa de prueba)** Auditoría profunda y manual de tests con mutantes (a mano y con mutator y crapper, Stryker o mutmut, previa aprobación) y refactores en una copia, y señala cuáles no protegen nada, cuáles impiden refactorizar y qué reglas de negocio quedaron sin test. |
| `code:test-review` | Revisión rápida y automática al planear y al escribir tests: asegura TDD, FIRST y cobertura de las reglas de negocio, y corrige los que no protegen nada, están atados al cómo, abusan de mocks, son complejos o tienen nombre técnico. |
| `code:dev-work` | Principios para escribir o cambiar código: siempre en una rama propia, primero que funcione, después que esté bien, con evidencia de que anda. Basada en las reglas de Robert C. Martin (Uncle Bob) y Lauren Tan. |
| `code:implement` | **(En etapa de prueba)** Implementa un spec o un plan como pair programming: avanza por etapas, se detiene en cada una para que revises y ajustes, y commitea solo cuando la apruebas. Con un spec de `/matt:to-spec` y `/matt:to-tickets` sigue el orden de los tickets de `matt:implement-spec`, de a uno. |
| `tools:diagrama-hardware` | Dibuja esquemáticos y diagramas de conexionado de circuitos como SVG con schemdraw. Basada en `schemdraw-circuit-generator` de takazudo/claude-resources. |
| `learn:doc` | **(En etapa de prueba)** Divide un tema en conceptos y escribe un doc de estudio aislado por cada uno (`01-<concepto>.md`; el número es el orden recomendado), para decidir: marco desde cero, buenas y malas prácticas, cuándo implementar y cuándo no, alternativas, cómo medir y probar, un escenario de decisión con métricas y un quiz. No depende de un stack. |
| `tools:el-gremio` | Somete una decisión a 5 asesores que la analizan por separado, se revisan a ciegas y cierran con el veredicto de un presidente. |
| `tools:informe-cambios` | **(En revisión)** Escribe un informe de cambios para enviar a un cliente: un `.md`, un PDF general y un PDF por etapa, cada cambio con su porqué, cómo se detectó y qué cambia. |
| `learn:dev` | **(En etapa de prueba)** Genera dos `.html` (fundamentos y avanzado) y un proyecto ejecutable que te enseñan a implementar un concepto en un stack concreto: escalera de práctica con tests, implementación completa, ejercicios de error, seguridad, mantenimiento, medición y límites. Puedes enlazar tu repo para leer su código y hacer una tarea sobre él. |
| `learn:learn` | **(En etapa de prueba)** Punto de entrada (`/learn <tema>`): mide tu nivel, investiga una sola vez y genera el repo de estudio completo, con un doc por concepto y, si indicas un stack, `fundamentos.html`, `avanzado.html` y `proyecto/`. |
| `learn:research` | **(En etapa de prueba)** Investiga un tema en fuentes primarias (`/learn:research <tema>`) y deja la investigación en `fuentes/research/`, sin escribir ningún doc. Cuando quieras el material, `learn:doc`, `learn:dev` o `learn:learn` la usan sin volver a investigar. Con `--hyper` investiga con [hyperresearch](https://github.com/jordan-gibbs/hyperresearch), más profundo y lento. |
| `tools:policy` | **(En etapa de prueba)** Prepara los documentos legales para lanzar un repositorio: política de privacidad y de seguridad, `SECURITY.md`, términos, cookies, proveedores, procedimientos y un checklist de trámites, todo a partir de lo que el código hace de verdad. |
| `tools:readme` | Escribe o reescribe el `README.md` de un proyecto a partir de relevar todo el repo, en dos modos: completo (la vitrina con logo, badges, features, uso y diagrama) o simple (`/tools:readme simple`: solo los comandos, versiones, configuración, deploy y versionado para operar los entornos de desarrollo, pruebas y producción). |
| `learn:referencia` | Suma un repo o un sitio (`/learn:referencia <url>`), o la ruta de tu carpeta de libros y apuntes (`--docs <ruta>`), a la base de referencias de desarrollo que consultan `learn:roadmap` y `learn:research`. |
| `code:cuestioname` | **(En etapa de prueba)** Sortea una parte del sistema de tu proyecto y te toma un cuestionario HTML de 4 preguntas sobre cómo funciona y cómo está implementada; cada error se explica y se vuelve a preguntar con otros datos. |
| `code:comments-review` | Borra los comentarios del código dentro del alcance y escribe de nuevo solo los que el código necesita. |
| `learn:roadmap` | Investiga temas en distintas fuentes y escribe un roadmap de estudio aplicado a tu proyecto, o un vistazo general del área si no tienes uno, con el enlace de cada fuente. |
| `tools:use-cases` | Genera el documento de casos de uso de un proyecto (actores, historias de usuario y reglas de negocio) para alguien no técnico. |

## Instalación

Requiere [Claude Code](https://docs.anthropic.com/en/docs/claude-code) y Linux o macOS: los nombres de las carpetas llevan `:`, que Windows no admite.

```bash
git clone https://github.com/CiroMirkin/tool-skills.git
cd tool-skills
mkdir -p ~/.claude/skills
ln -s "$PWD"/{learn,code,tools}/*:* ~/.claude/skills/
```

Los enlaces hacen que un `git pull` actualice las skills. Para instalar solo una, enlaza únicamente su carpeta. Las skills nuevas aparecen al abrir una sesión nueva.

Algunas skills necesitan algo más:

- **`tools:diagrama-hardware`**: Python 3 con `schemdraw` y `matplotlib`. Con [uv](https://docs.astral.sh/uv/) alcanza con `uv run --no-project --with schemdraw --with matplotlib python script.py`. Para simular el circuito usa `ngspice` (`sudo apt install ngspice`); si falta, la skill pregunta antes de instalarlo.
- **`code:dev-work`**: usa `code:test-review`, así que conviene instalar las dos, y [dryer](https://github.com/unclebob/dryer) para buscar duplicación (pide aprobación antes de instalarlo).
- **`code:implement`**: usa `code:dev-work`, `matt:tdd`, `matt:code-review` y `tools:tell-me`; para specs con tickets, también `matt:implement-spec`.
- **`learn:research`**: internet y la carpeta `learn:referencias-base`. La usan `learn:learn`, `learn:doc` y `learn:dev` para investigar, así que hay que instalarla con cualquiera de ellas. La opción `--hyper` necesita además [hyperresearch](https://github.com/jordan-gibbs/hyperresearch) (`uv tool install hyperresearch`); si falta, la skill pregunta antes de instalarlo.
- **`learn:doc`**: Python 3 y `curl`, las skills `learn:research`, `diagram-design` y `humanizer`, y las herramientas para compilar y correr el código que el doc muestre.
- **`learn:dev`**: Python 3, [uv](https://docs.astral.sh/uv/) (instala `pygments` al correr), Node.js y Docker para el proyecto de ejemplo del stack. Usa las skills `learn:research`, `diagram-design` y `humanizer`. Las lecciones se guardan en `learn:dev/memoria/`, que git ignora.
- **`learn:learn`**: no instala nada propio, pero llama a `learn:research`, a `learn:doc` y a `learn:dev` y comparte con ellas la carpeta del tema (`CONTEXT.md` y `fuentes/research/`), así que conviene instalar las cuatro.
- **`tools:informe-cambios`**: Node.js con `npm` (instala sus dependencias la primera vez), Python 3 e internet para bajar las fuentes. Usa la skill `humanizer` y `pdftoppm` para revisar los PDF.
- **`learn:referencias-base`**: no es una skill, es la carpeta con `referencias.md` que leen `learn:roadmap`, `learn:research` y `learn:referencia`. Si instalas esas por separado, enlaza también esta carpeta. Guarda en `documentos-locales.md`, que git ignora, la ruta de tu carpeta de documentos personales; las skills eligen ahí solo los que aportan algo y leen únicamente las partes necesarias (un PDF por páginas, salvo que pidas leerlo completo). Para Word, PowerPoint, Excel, EPUB y HTML usan [MarkItDown](https://github.com/microsoft/markitdown), que los pasa a markdown en `~/.cache/learn-docs/`: `uv tool install 'markitdown[docx,pptx,xlsx]'`. Los PDF siguen con `pdftotext` (de `poppler-utils`); antes de abrir uno, `marcadores.py` saca su árbol de capítulos de los marcadores del archivo, con `uv` y `pypdf`, y lo guarda en la misma caché.

## Uso

Escribe el nombre de la skill en Claude Code, o pide la tarea con tus palabras y Claude la activa solo:

```text
/tools:readme
/learn:roadmap armá un roadmap de estudio sobre este tema
/tools:informe-cambios arma el informe para el cliente
```

## Cómo funciona

![Diagrama de contexto](docs/images/contexto.svg)

Claude Code carga las skills desde `~/.claude/skills` y ejecuta la que corresponde a tu pedido. Según la skill, investiga en la web, instala dependencias, y lee o escribe archivos de tu máquina.
