# Migración

Una serie de cambios chicos, sin big bang. La red de seguridad de cada paso es el chequeo de tipos, los tests y `next build` (o el build del proyecto): si falta alguno, se dice antes de empezar y el usuario decide si sigue.

## Por dominio

Empezar por el dominio que más duele y tiene tests: el punto caliente del relevamiento, el que más cambió en el último tiempo. Orden habitual: primero sacar el dominio de `lib`, que es la ganancia más grande; después los ciclos; después las fugas de `components` hacia `app`. Las rutas se quedan en `app/`; se mudan los hooks y componentes que no pertenecen a una ruta.

1. Crear la rama del dominio.
2. Crear `features/<dominio>/`, mover sus archivos y dejar re-exports en las rutas viejas para no romper a nadie todavía.
3. Correr tipos, tests y build. Hecho cuando todo está en verde.
4. Borrar los re-exports, actualizar los imports a la puerta y volver a correr el grafo. Hecho cuando el build está en verde y el grafo no tiene ciclos nuevos contra la línea base.
5. Un PR por dominio, y repetir con el siguiente.

## Verificar un ciclo roto

1. Reproducir el import que falla con el ejemplo más chico.
2. Correr el build además del servidor de desarrollo: `next dev` compila las rutas a medida que se piden y `next build` las compila todas, así que el orden de evaluación cambia.
3. Volver a correr el grafo y confirmar que la arista desapareció.
4. Agregar la regla que impida que vuelva. Si el ciclo se acepta, el test documenta su condición.

## Reglas de grafo

Se proponen al final, en el reporte, y se agregan con aprobación:

| Qué protege | Cómo |
| --- | --- |
| Ciclos de archivo | `dependency-cruiser` con `no-circular`, `madge --circular` o `import/no-cycle` |
| Ciclos de carpeta | `dependency-cruiser` con alcance de carpeta |
| Dirección `app > features > shared` | `no-restricted-imports` o una regla de `dependency-cruiser` |
| Imports profundos | `no-restricted-imports` sobre `@/features/*/*` salvo `index` |
| Fugas de entorno | `server-only` en cada módulo de servidor |

## Tests

Cada nivel prueba algo distinto. Unitarios: las reglas de dominio dentro de la feature, sin Next.js. Integración: los server actions con una base de prueba. Contrato: la puerta exporta lo que los consumidores necesitan. Arquitectura: el grafo, con las reglas de arriba en CI. E2E: los flujos críticos después de mover rutas.

Los mocks van en la frontera (la base, el servicio externo), no en las reglas de dominio. Para escribirlos, `code:test-review`.
