---
name: code:screaming-audit
description: Auditoría profunda y manual de la organización de un proyecto TypeScript. Decide con pesos entre dejar y sumar reglas, capas con carpeta por entidad o screaming (features por capacidad de negocio), y lo aplica de a un dominio por vez con el grafo de dependencias como prueba.
disable-model-invocation: true
---

# Auditar la organización (deep)

Una arquitectura **screaming** ordena el código por lo que hace el negocio: las carpetas de arriba nombran las capacidades del negocio. Si la estructura se sostiene lo decide el **grafo de dependencias**, no el árbol de carpetas.

El vocabulario, los principios y los casos viven en `code:screaming-review`: invocarla antes de empezar y usar su `glosario.md`, `principios.md` y `casos.md` tal cual. Acá se suma lo que solo aparece mirando el proyecto entero: la evaluación, el diagnóstico completo y la migración.

Screaming se aplica solo si gana la evaluación del paso 4. Si no gana, el trabajo es mejorar la organización y la división de los archivos sin crear features, con el resultado que dé la evaluación.

## Alcance

El repo entero, o la carpeta que el usuario nombre. Si el repo tiene varias apps, preguntar cuál.

## Pasos

1. **Glosario**: si no existe `~/.config/code-screaming/glosario-leido`, mostrar al usuario la sección *Módulo y componente* del `glosario.md` de `code:screaming-review`, textual, y esperar su respuesta con tres opciones: *leído y entendido*, *no volver a mostrar* (recomendada solo si los conceptos le son muy familiares o usa la skill seguido) y *tengo dudas*. Con *no volver a mostrar*, crear ese archivo. Con *tengo dudas*, responderlas antes de seguir. Hecho cuando el usuario confirmó o el archivo existe.
2. **Dividir**: invocar `code:split-files` sobre el alcance, para que el grafo del paso 3 mida archivos con una sola cosa. Hecho cuando `code:split-files` reportó y todo está en verde.
3. **Relevar**, sin cambiar nada:
   - **Entidades y actores**: las entidades de negocio y los actores, buscados en `GLOSSARY.md`, casos de uso, ADRs y el esquema de datos. Si no están escritos, una sola pregunta al usuario con la lista que se deduce del código: el código muestra qué hay y el usuario confirma qué es dominio.
   - **Inventario**: por entidad, cuántos archivos tiene y en qué carpetas técnicas está repartida.
   - **Radio de cambio**: con `git log`, cuántas carpetas y archivos tocan los últimos cambios de cada regla de negocio.
   - **Puntos calientes**: con `git log` de los últimos tres meses (o los últimos 100 commits si hay menos actividad), los archivos y las entidades que más cambiaron. Ordenar un dominio paga cuando se lo vuelve a tocar, así que pesan más los que cambian seguido.
   - **Propuestas rechazadas**: las que `docs/arquitectura.md` registra como rechazadas, para no volver a proponerlas salvo que su motivo ya no se cumpla.
   - **Grafo**: correr la herramienta de grafo que el proyecto ya tenga; si no hay, `npx madge --circular --extensions ts,tsx` y `npx depcruise` sin instalar nada en el proyecto. Contar ciclos de archivo, ciclos de carpeta, fan-in de `lib`/`shared`, imports profundos entre carpetas de dominio y fugas de entorno.
   - **Cajón**: porcentaje de archivos de `lib`/`shared`/`utils` con vocabulario de dominio.

   Hecho cuando cada entidad tiene inventario y radio de cambio, y el grafo tiene sus conteos guardados como **línea base**.
4. **Evaluar** con las señales y pesos de [`evaluacion.md`](evaluacion.md), usando solo datos del paso 3. Hecho cuando cada señal tiene su dato, hay un resultado elegido y, salvo con *Screaming*, está calculado qué lo haría cambiar.
5. **Diagnosticar**: cruzar el relevamiento con los casos de `code:screaming-review` y anotar cada caso encontrado con su evidencia. Si el resultado es *Screaming* o ya hay features, aplicar a cada feature la prueba de borrado de *Tamaño de las features* en `evaluacion.md`. Hecho cuando cada ciclo, cada import cruzado y cada archivo con dominio en el cajón tiene un caso asignado o quedó dicho por qué está bien, y ningún hallazgo repite una propuesta rechazada vigente.
6. **Reportar** antes de tocar nada. Primero la evaluación, como dice *Cómo se muestra* en `evaluacion.md`. Después los hallazgos, cada uno con un id correlativo (S1, S2…) para aprobar por id, `archivo:línea` del import o el archivo, el caso y la corrección propuesta. Después el plan: los dominios en el orden en que se migran, empezando por el punto caliente que tiene tests. Hecho cuando el usuario aprobó ids o el plan.
7. **Debatir** cada dominio aprobado antes de moverlo, con `matt:grilling`: qué entra en la feature y qué queda afuera, qué exporta su puerta, qué va a `shared` y qué tests sobreviven a la mudanza. Si el usuario rechaza un hallazgo o un dominio por un motivo que una auditoría futura necesitaría para no volver a proponerlo, anotarlo para el paso 9; los motivos pasajeros ("ahora no") no se anotan. Hecho cuando cada dominio aprobado tiene su forma decidida o quedó rechazado.
8. **Aplicar** lo aprobado siguiendo [`migracion.md`](migracion.md): un dominio por vez, cada uno en su rama, con el build en verde entre paso y paso, sin push ni PR. Hecho cuando cada dominio aprobado está migrado, el grafo no tiene ciclos nuevos contra la línea base y cada ciclo que queda está registrado como **aceptado**.
9. **Registrar** en `docs/arquitectura.md` el resultado y su tabla de señales como dice *Cómo se muestra*, los ciclos aceptados, que es lo que lee `code:screaming-review`, y las propuestas rechazadas, cada una con su motivo y la condición que la volvería a abrir. Hecho cuando el archivo refleja el estado después de aplicar.
