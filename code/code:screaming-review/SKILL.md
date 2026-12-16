---
name: code:screaming-review
description: Revisa que el código recién escrito, movido o creado respete la organización del proyecto (features y su puerta, shared sin dominio, sin ciclos nuevos ni fugas de entorno). Usar al terminar de escribir, mover o crear archivos de código en TypeScript, o cuando code:screaming-audit lo pida.
---

# Revisar la organización (fast)

Una arquitectura **screaming** ordena el código por lo que hace el negocio, y se sostiene o no en el **grafo de dependencias**, no en el árbol de carpetas. Esta revisión mira solo el diff para que lo nuevo no la degrade. Evaluar si conviene screaming y migrar es trabajo de `code:screaming-audit`.

Referencia: el vocabulario (módulo, componente, arista, ciclo, barril, fuga de entorno) en [`glosario.md`](glosario.md); la dirección, la puerta, shared y ADP en [`principios.md`](principios.md); cómo detectar y corregir cada problema en [`casos.md`](casos.md).

## Alcance

Los archivos de código del diff sin commitear; si está limpio, los del último commit. Al terminar de escribir, mover o crear código, el alcance es el propio diff y se corre sin que el usuario lo pida.

Si en el mismo diff también se corre una revisión de calidad que reestructura código (por ejemplo `thermo-nuclear-code-quality-review`), esta va después, para revisar los archivos y los imports como quedaron.

## Modo

Lo decide `docs/arquitectura.md` si existe (lo escribe `code:screaming-audit`). Si no, el árbol: con `features/` o `modules/` es **screaming**; si no, **reglas**.

- **Reglas**: sin ciclos nuevos, sin fugas de entorno, sin `export *` nuevos, sin helpers duplicados del canónico, sin lógica de feature en caminos compartidos y sin archivos de más de 150 líneas que se puedan dividir. Un archivo con dominio que cae en `lib`/`utils`/`shared` no se mueve, pero se reporta como señal para volver a evaluar.
- **Capas con carpeta por entidad**: lo de *Reglas*, y cada archivo nuevo con dominio va a la carpeta de su entidad dentro de su capa, no en `lib`/`utils`/`shared` ni suelto en la raíz de la capa.
- **Screaming**: lo de *Reglas*, dirección `app > features > shared`, imports a otra feature solo por su puerta y `shared` sin dominio ni imports a features.

## Pasos

1. **Leer el diff** y marcar cada import agregado o cambiado y cada archivo nuevo o movido, contra las reglas del modo y los casos de `casos.md`. Hecho cuando cada import y cada archivo del alcance quedó como *bien* o con su caso.
2. **Ciclos**: si el diff agrega o cambia imports, correr `npx madge --circular --extensions ts,tsx <src>` y comparar con los ciclos aceptados de `docs/arquitectura.md`. Un ciclo que no está registrado y que toca un archivo del diff es hallazgo. Hecho cuando madge corrió o el diff no tocó imports.
3. **Corregir** lo que rompió el código de este turno, según `casos.md`, y correr el chequeo de tipos y los tests de los archivos tocados. Lo que ya estaba antes del turno se lista sin tocar. Hecho cuando no queda hallazgo propio sin corregir y todo está en verde.
4. **Señales**: si `docs/arquitectura.md` tiene la tabla de señales, recalcular las que el diff pudo mover (archivos, carpetas donde vive cada entidad, actores, ciclos, archivos de dominio en el cajón). Hecho cuando cada señal recalculada tiene su dato nuevo.
5. **Reportar** en pocas líneas: qué se corrigió, lo anterior al turno con un id correlativo (R1, R2…) para aprobar por id, `archivo:línea` y su caso, o "sin hallazgos". Si una señal pasó a cumplirse, decirlo con su dato y recomendar `/code:screaming-audit` una vez.
