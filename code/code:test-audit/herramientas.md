# Instrumentos de test-audit: mutator y crapper, Stryker y mutmut

Referencia del paso 4 (mutación) y del paso 7 (huecos). Fuentes: `github.com/unclebob/mutator` y `github.com/unclebob/crapper`, licencia 0BSD, repos jóvenes. Soportan Clojure, Java, Go, TypeScript/JavaScript, Rust y Python. En TypeScript/JavaScript y Python también son opción Stryker (`stryker-mutator.io`) y mutmut (`github.com/boxed/mutmut`), maduras y más usadas.

## Qué opción ofrecer

- **Clojure, Java, Go, Rust**: mutator y crapper.
- **TypeScript/JavaScript**: mutator y crapper, o Stryker.
- **Python**: mutator y crapper, o mutmut.

En los dos últimos, el pedido de aprobación muestra las dos opciones y el usuario elige. Diferencias para que elija: mutator y crapper dan el orden de CRAP y una sola herramienta para todo el repo; Stryker y mutmut traen más tipos de mutantes (Stryker también borra bloques y vacía strings y arrays) y Stryker dice qué test mató cada mutante. Con Stryker o mutmut se puede sumar crapper solo para el orden de CRAP: va en el mismo pedido.

## Aprobación única

Un solo pedido al usuario, con todas las herramientas juntas, antes de clonar o instalar nada. Para mutator y crapper el pedido lista:

- **Clones**: `unclebob/crapper` y `unclebob/mutator`, uno al lado del otro (`mutator` exige `../crapper`), en `<scratchpad>/herramientas/`.
- **`.venv`**: lo crea la primera corrida de cada herramienta. Anotar en el reporte dónde quedó.
- **En la copia del proyecto**: `coverage` y `pytest` en el Python del proyecto, `@vitest/coverage-v8` en `node_modules` (sin editar `package.json`), y las carpetas `.metrics/` y `target/mutation-workers/`.
- **Fuera de la copia, en la máquina del usuario**: `cargo-llvm-cov` en `~/.cargo/bin` (Rust, si no hay `cargo-llvm-cov` ni `tarpaulin`) y el plugin JaCoCo 0.8.12 en `~/.m2` (Java). Decir cuáles aplican al stack del alcance.

Para Stryker lista `@stryker-mutator/core` y el runner que encaje (`@stryker-mutator/vitest-runner`, `jest-runner`, `mocha-runner`) en `node_modules` de la copia, sin editar `package.json`, un `stryker.config.json` en la raíz de la copia y las carpetas `reports/mutation/` y `.stryker-tmp/`. Para mutmut lista `mutmut` y `pytest` en el Python del proyecto, la sección `[tool.mutmut]` en el `pyproject.toml` de la copia si hace falta acotar rutas, y la carpeta `mutants/` que mutmut crea.

Hecho cuando el usuario respondió. Sin aprobación: mutantes a mano, y el reporte lo dice y nombra una vez la herramienta que encaja.

## Cómo correr

Desde la raíz de la copia. El README las muestra como `./crapper` y `./mutator` dentro de su carpeta: la primera vez, comprobar cómo se invocan desde la raíz de la copia.

- **crapper**: `crapper` imprime la tabla, peor CRAP primero, y escribe `.metrics/crap.edn`. Variantes: `--use-existing-coverage`, `--changed`, rutas o fragmentos de ruta como argumento.
- **mutator**: `mutator --scan <ruta>` lista los sitios sin correr tests. `mutator <archivo o carpeta>` los corre. Variantes: `--changed`, `--use-existing-coverage`, `--no-coverage`, `--test-command "<comando>"`, `--max-workers N`.
- **Orden**: crapper primero (también genera la cobertura que mutator usa), después mutator sobre los archivos de los módulos de valor, en orden de CRAP. La primera corrida de un árbol ejecuta todos los mutantes cubiertos: empezar por un archivo y, si va a tardar, correrla en segundo plano.
- **Salida de mutator**: `0` todos muertos, `2` la línea base falla (es un error, no una muerte: se diagnostica como el rojo del paso 1), `3` sobrevivió algún mutante.

## Leer los resultados

`mutator` escribe `.metrics/mutate/<namespace>.edn`: por función, `:killed`, `:survived`, `:uncovered` y `:sites`.

- **Vivo** (`:survived`): se clasifica como en el paso 4 (equivalente, *Mentiroso* o *Hueco*).
- **Sin cobertura** (`:uncovered`): ningún test ejecuta esa línea, así que mutator no la corre. Va como candidato a *Hueco*, con el sitio y la función.
- **Muerto** (`:killed`): mutator no informa qué test lo mató. Para los muertos que sostienen un hallazgo (un *Duplicado*, un test dudoso), repetir el mutante a mano con `--test-command` acotado al archivo de ese test.
- **Alcance de los mutantes**: operadores aritméticos y de comparación, `true`/`false`, `&&`/`||` y sus equivalentes por lenguaje. No quita chequeos ni borra código de producción, así que esos mutantes del paso 4 siguen a mano.

## Stryker

Desde la raíz de la copia. `stryker.config.json` mínimo: `"testRunner"` con el runner del proyecto, `"mutate"` con los archivos de los módulos de valor, `"coverageAnalysis": "perTest"` y `"reporters": ["clear-text", "json"]`.

- **Correr**: `npx stryker run`. Acotar con `--mutate "<glob>"`; con varios módulos, empezar por uno y, si va a tardar, correrlo en segundo plano. `--incremental` reusa la corrida anterior.
- **Leer** `reports/mutation/mutation.json`: por archivo, cada mutante con `status`, `mutatorName`, `location` y `killedBy`.
- **Estados**: `Killed` es muerto y `killedBy` da el test, así que no hace falta repetirlo a mano. `Survived` se clasifica como en el paso 4. `NoCoverage` va como candidato a *Hueco*. `Timeout` cuenta como muerto pero se anota. `CompileError` y `RuntimeError` no son muertes: son mutantes inválidos y se descartan.
- **Línea base**: si la corrida inicial falla, Stryker aborta; es un error y se diagnostica como el rojo del paso 1.

## mutmut

Desde la raíz de la copia, con mutmut 3. Corre `pytest` sobre una copia propia en `mutants/`.

- **Acotar**: `[tool.mutmut]` en `pyproject.toml` con `paths_to_mutate` (los módulos de valor) y, si hace falta, `tests_dir`.
- **Correr**: `mutmut run`. Si va a tardar, en segundo plano.
- **Leer**: `mutmut results` lista los no muertos con su id; `mutmut show <id>` muestra el diff del mutante. `mutmut browse` es interactivo: no usarlo.
- **Estados**: `killed` es muerto, pero mutmut no dice qué test lo mató: para los que sostienen un hallazgo, repetirlo a mano con `pytest` acotado a ese test. `survived` se clasifica como en el paso 4. `no tests` va como candidato a *Hueco*. `timeout` cuenta como muerto pero se anota. `suspicious` se revisa a mano. Si la línea base de `pytest` falla, mutmut no corre los mutantes: es un error, como el rojo del paso 1.

## Leer CRAP

`CRAP = CC² × (1 − cobertura)³ + CC`. De 1 a 5 es riesgo bajo, de 5 a 30 vale mirarlo, más de 30 es complejo y poco probado. Sirve para ordenar dónde mirar primero. Si el reporte muestra 0% de cobertura en todo un lenguaje, es probable que la cobertura no haya corrido (crapper puntúa en 0% el lenguaje cuando falta la herramienta o falla la corrida) y no que falten tests: verificar antes de usar el orden.

## Fuera de estas opciones

Nombrar una vez, sin instalar: PITest (JVM sin Maven), Infection (PHP), cargo-mutants (Rust).
