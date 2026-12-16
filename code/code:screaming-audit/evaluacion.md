# Evaluación

Cada señal suma o resta puntos. Cada punto cita el dato del relevamiento que lo justifica; una señal sin dato no suma. Los puntos son el cálculo interno de la skill: el usuario ve señales, datos y condiciones, nunca puntos (ver *Cómo se muestra*).

## Requisito

Las entidades de negocio y sus actores están confirmados. Sin dominios conocidos, cualquier carpeta por entidad o por feature es inventada y obliga a mover los archivos dos veces: el resultado es *Dejar y sumar reglas*, sin importar el puntaje.

## Señales

| Señal | Peso |
| --- | --- |
| 3 o más entidades viven repartidas en 4 o más carpetas de arriba (por inventario: para cambiar cualquiera hay que saltar entre carpetas) | +3 |
| Un segundo actor tiene al menos una pantalla con reglas propias sobre una entidad que otro actor también usa (el admin gestiona los productos o las órdenes que el cliente compra) | +2 |
| Al menos un ciclo de archivo en ejecución. Un ciclo de solo tipos es hallazgo y no suma, porque no puede dar `ReferenceError` | +2 |
| 2 o más ciclos de carpeta | +2 |
| `lib`/`shared` pasa los 20 archivos y más del 30% tiene vocabulario de dominio | +2 |
| 50 o más archivos | +2 |
| Dos dominios tocan los mismos archivos en cada cambio (`git log`) | +1 |
| Un test de una regla necesita importar media app | +1 |
| Menos de 50 archivos | -3 |
| Prototipo que todavía puede cambiar de rumbo | -2 |

## Decisión

Tres resultados, de menos a más movimiento. Los tres incluyen las reglas del primero.

- **Menos de 3**: *Dejar y sumar reglas*. No se mueve nada de carpeta: romper los ciclos, `server-only` en los módulos de servidor, exports nombrados en vez de `export *` y las reglas de grafo de `migracion.md`.
- **De 3 a 5**: *Capas con carpeta por entidad*. Para cuando crecen las entidades con un solo actor. Las capas siguen arriba (`actions/`, `components/`, `interfaces/`, `store/`) y adentro de **cada una** hay una carpeta por entidad (`actions/order/`, `interfaces/order/`). Lo genérico de una capa se separa de lo que tiene dominio (`components/ui/Spinner.tsx` y `components/order/OrderStatus.tsx`). Lo que tiene dominio sale de `lib`/`utils` hacia la carpeta de su entidad. Lo que ya vive junto a una ruta y solo esa ruta usa, se queda ahí.
- **6 o más**: *Screaming*. Features por capacidad de negocio, migradas de a un dominio, empezando por el que más duele y tiene tests.

Si hay un plan concreto de segunda app, paquete o división de equipos, el reporte suma una línea sobre *paquetes en un monorepo* como paso siguiente, sin aplicarlo.

## Tamaño de las features

Después de elegir screaming, el tamaño corrige el corte:

- **Feature gigante**: 40 o más archivos, varios actores y reglas que no se relacionan. Se parte por actor.
- **Feature enana**: muchas features con dos archivos cada una y un grafo que parece un laberinto es sobre-ingeniería. Se fusionan las que cambian juntas.

**Prueba de borrado**: para cada feature, imaginar que se borra y su código vuelve a quien la usa. Si eso concentra complejidad que hoy está repartida, la feature se gana su lugar. Si solo la cambia de lugar (una puerta que reexporta lo mismo que tiene adentro, una feature que pasa llamadas a otra), es enana aunque tenga muchos archivos: se fusiona con la que la usa.

## Sobre-ingeniería

Forma reconocible de pasarse: un `shared` para una función de tres líneas, un linter de fronteras propio antes de que las fronteras sean estables, una migración completa en una sola rama, o diez paquetes para evitar un helper de tres líneas en nombre de "cero ciclos".

## Cómo se muestra

El reporte y `docs/arquitectura.md` muestran el resultado con la fecha, una tabla con cada señal y, salvo con *Screaming*, qué tendría que pasar para que el resultado cambie. Ejemplo:

> **Resultado del análisis actual (16/12/2026): capas con carpeta por entidad**
>
> | Señal | Hoy | Se cumple cuando | Cómo se mide |
> | --- | --- | --- | --- |
> | Entidades repartidas en 4 o más carpetas | 4 (order, product, address, user) | 3 o más | Carpetas de arriba con archivos de cada entidad |
> | Actores con reglas propias sobre una entidad compartida | 1 (cliente) | 2 o más | Pantallas y actions bajo `admin/` que gestionan productos u órdenes |
> | Ciclos de archivo en ejecución | 0 | 1 o más | `madge --circular`, sin contar los de solo tipos |
>
> **Qué tendría que pasar para pasar a screaming**: que el admin tenga una pantalla con reglas propias sobre productos u órdenes, o que aparezca un ciclo de archivo en ejecución.

Para escribir *Qué tendría que pasar*, calcular qué señales, solas o combinadas, llevan el puntaje al umbral del resultado siguiente, y escribirlas como hechos del proyecto. Si son varias, la más cercana primero.
