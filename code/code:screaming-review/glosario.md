# Glosario

## Módulo y componente

Cuando digo **módulo**, hablo de un archivo `.ts` o `.tsx`. Cuando digo **componente**, lo digo en el sentido de Robert Martin, autor de *Clean Architecture*: un grupo cohesivo de módulos que se libera junto, no un componente de React. Una feature es un componente en ese sentido; un botón de React, en cambio, es un módulo.

## Dependencia

Hay una **arista** de A hacia B cuando A importa B. La dirección importa: A conoce a B, B no necesariamente conoce a A. Cuentan como arista el `import` estático, el `export ... from`, el `import()` dinámico y el `require` de CommonJS.

`import type` es distinto: TypeScript lo borra al compilar, así que en ejecución no carga el módulo, pero sigue siendo una dependencia de diseño (si el tipo cambia, el consumidor se entera). Para el grafo de ejecución no es arista; para el grafo conceptual, sí.

## Ciclo

Un camino de aristas que vuelve al punto de partida. Directo (A importa B y B importa A), indirecto (A > B > C > A) o de longitud uno (un archivo que se importa a sí mismo).

Se mide en dos granularidades y las dos lecturas son ciertas. **Ciclo de archivo**: puede fallar al ejecutar. **Ciclo de carpeta**: `main/index.ts` importa `utl/helper.ts` y `utl/helper.ts` importa `main/utl.ts`; no hay ciclo entre archivos, pero las carpetas `main` y `utl` no son independientes.

Cómo falla un ciclo de archivo: en ESM (Next.js con TypeScript) da un `ReferenceError` de inicialización. En CommonJS el módulo recibe una copia parcial de `exports` y ve `undefined` en lo que todavía no se cargó, sin error en el momento del ciclo, así que el síntoma aparece después y lejos de la causa.

## Fan-in, fan-out e inestabilidad

**Fan-in**: cuántos módulos dependen de él. **Fan-out**: de cuántos depende él. **Inestabilidad** `I = fan-out / (fan-in + fan-out)`, de 0 (estable) a 1 (inestable).

Mucho fan-in y poco fan-out es estable: bueno para infraestructura (`lib/db/prisma.ts` con fan-in 44), malo para una regla de negocio, que debería poder cambiar sin arrastrar al sistema (`model/item.ts` con fan-in 16 obliga a revisar 16 archivos en cada cambio del item).

## Fuga de entorno

En Next.js el grafo tiene una segunda etiqueta: en qué entorno corre cada módulo. Un client component que importa un módulo con acceso a la base no forma ciclo, pero manda código de servidor al navegador. Next.js lo llama *environment poisoning*; `import 'server-only'` al principio del módulo de servidor convierte esa fuga en un error de build.

## Barril

Un `index.ts` que reexporta otros módulos. El consumidor importa el barril y el barril importa todo lo que exporta, incluido lo que el consumidor no usa. Si uno de esos módulos importa al consumidor, aparece un ciclo que no existía entre los archivos originales.

Un barril es una buena **puerta** (API pública) cuando exporta con nombre la superficie estable. `export *` de cada archivo interno lo vuelve un nodo con fan-out máximo y esconde qué es público de verdad.
