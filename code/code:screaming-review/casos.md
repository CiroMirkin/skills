# Casos

Cada caso dice cómo se detecta y cómo se corrige.

## Dominio repartido por capa

**Detectar**: el radio de cambio de una regla cruza 4 o más carpetas técnicas. Ejemplo: la regla de precios vive en `actions/items/precios.ts`, `lib/items/precio.ts`, `lib/items/guardar-precio.ts`, `components/Precios/RegistroPrecios.tsx` y `schema/precio.ts`.

**Corregir**: crear `features/items/` y mover los cinco adentro, con su puerta `features/items/index.ts` exportando lo que usan las rutas.

## Cajón

**Detectar**: más del 30% de `lib`/`shared`/`utils` tiene vocabulario de dominio y `actions` o `app` lo importan masivamente. Ejemplo: `lib/calcular-stock.ts` en `shared`.

**Corregir**: cada archivo con dominio va a la feature dueña. En `shared` queda solo lo que cumple las cuatro condiciones de `principios.md`.

## Shared que importa una feature

**Detectar**: una arista de `shared/` hacia `features/`. Ejemplo: `shared/formato.ts` importa `features/items/precio.ts` para formatear precios.

**Corregir**: el módulo tiene dueño de negocio, entonces se muda a la feature. Si dos features lo necesitan, `app` pasa el dato o se extrae un primitivo genérico (`formatearMoneda`) a `shared`.

## Ciclo de archivo

**Detectar**: `madge --circular` lo lista, o el build lanza un `ReferenceError` de inicialización, o un test falla según el orden de imports. Ejemplo: `items/precio.ts` importa `lotes/costo.ts` y `lotes/costo.ts` importa `items/precio.ts` para `redondear`.

Si son solo tipos (la arista se borra al compilar), es hallazgo pero sin riesgo de `ReferenceError`: se corrige importando el archivo directo en vez del barril.

**Corregir**: reproducirlo con el import más chico, mover `redondear` a un tercer módulo que los dos usen (o DIP si es comportamiento), y agregar la regla de grafo que impida que vuelva.

## Ciclo de carpeta sin ciclo de archivo

**Detectar**: `depcruise` con alcance de carpeta, o un script sobre el grafo. Ejemplo: `items/lista.ts` importa `lotes/helper.ts` y `lotes/alta.ts` importa `items/tipo.ts`.

**Corregir**: encontrar el helper o el tipo compartido y moverlo a la feature dueña o a un tercer módulo. Sin mover carpetas enteras.

## Barril que exporta todo

**Detectar**: un `index.ts` con `export *` de módulos sin relación, y un consumidor que arrastra código que no usa. Ejemplo: `components/index.ts` hace que `Paginacion` dependa de `EditarItemForm` y de `actions/items`.

**Corregir**: reemplazar `export *` por exports nombrados de la superficie pública. Los imports internos van directo al archivo.

## Import profundo a otra feature

**Detectar**: un import a `features/<otra>/` que no termina en la puerta. Ejemplo: `features/ventas/alta.ts` importa `features/items/lib/precio`.

**Corregir**: exportar lo necesario desde `features/items/index.ts` e importar de ahí. Si la puerta tendría que exportar internos para que funcione, la frontera está mal puesta.

## Dos features que siempre cambian juntas

**Detectar**: los mismos commits, los mismos tests, las mismas fechas en `git log`, y aristas en los dos sentidos.

**Corregir**: fusionarlas, o dejar la dependencia en un solo sentido. Mantener el ciclo no es opción.

## Helper duplicado del canónico

**Detectar**: el diff agrega una función que hace lo mismo que una que ya existe en el proyecto. Buscar por nombre parecido y por lo que hace, en `shared`/`lib` y en la feature. Ejemplo: `features/ventas/formatear-total.ts` reimplementa `shared/formato/formatear-moneda.ts`.

**Corregir**: usar la existente y borrar la nueva. Si a la existente le falta algo, extenderla en vez de crear una paralela. Duplicar entre features bajo la regla de tres es otra cosa: acá la versión canónica ya existe.

## Lógica de feature en un camino compartido

**Detectar**: el diff agrega una condición sobre una entidad o una feature adentro de un módulo de `shared` o de otra feature, aunque no sume ningún import. Ejemplo: `shared/tabla/ordenar.ts` suma `if (columna === 'precio' && fila.enOferta)`.

**Corregir**: la regla va a la feature dueña. El módulo compartido recibe un parámetro genérico (una función de comparación, una opción) y la feature se lo pasa.

## Archivo largo

**Detectar**: un archivo creado o tocado por el diff pasa las 150 líneas.

**Corregir**: invocar `code:split-files` sobre ese archivo. Si lo deja entero porque tiene una sola cosa o es una familia chica, se acepta y no es hallazgo.

## Fuga de entorno

**Detectar**: un archivo con `"use client"` que importa, directo o por cadena, un módulo con acceso a la base. También cuenta como hallazgo que ningún módulo de servidor tenga `server-only`, aunque hoy no haya fuga.

**Corregir**: `import 'server-only'` al principio de cada módulo de servidor, y que el client component reciba el dato por props o por un server action.

## Ciclo aceptable

**Detectar**: no hay riesgo de inicialización (ningún módulo del ciclo ejecuta nada en el tope), pasa por las puertas y hay un motivo real.

**Corregir**: no se rompe. Se registra como aceptado (`principios.md`), con su excepción en la regla de grafo, y se propone al usuario para su aprobación.
