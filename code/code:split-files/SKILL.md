---
name: code:split-files
description: Divide archivos para que cada uno tenga una sola función o clase, con modelos, tipos y esquemas aparte, sin mover nada de carpeta. Usar cuando el usuario pida dividir, partir o separar archivos, o cuando code:screaming-audit o code:screaming-review lo pidan.
---

# Dividir archivos

Un archivo se lee entero de una vez cuando tiene **una sola cosa**: una función, una clase o un componente, con su nombre en el nombre del archivo. Dividir deja los archivos en su carpeta; mover entre carpetas es trabajo de `code:screaming-audit`.

## Alcance

Lo que el usuario nombre (archivo, carpeta, rama). Si no nombra nada, los archivos del diff sin commitear; si está limpio, los del último commit. Cuando lo invoca `code:screaming-audit` o `code:screaming-review`, el alcance es el que esa skill pasa.

## Reglas

- **Una cosa por archivo**: cada función, clase o componente exportado vive en su propio archivo.
- **Familia chica**: varias funciones chicas que comparten dominio y cambian juntas se quedan en un archivo, nombrado por la familia. Ejemplo: `formatearFecha`, `formatearHora` y `formatearRango` en `formato-fecha.ts`.
- **Ayudante privado**: una función sin exportar que usa una sola función se queda en el archivo de esa función. Si la usan dos, va a su propio archivo.
- **Prueba de borrado**: antes de separar una pieza, preguntarse si borrarla concentraría la complejidad o solo la cambiaría de lugar. Una pieza que solo pasa la llamada a otra (un envoltorio que no agrega nada) no gana un archivo propio: se queda donde está o, si ya vive aparte, se borra y sus llamadores usan directo lo que envolvía.
- **Forma de los datos aparte**: modelos, tipos, interfaces y esquemas de validación van cada uno a su archivo, aunque un solo módulo los use.
- **El test acompaña**: si el archivo dividido tiene su archivo de test, el test también se divide y cada módulo nuevo queda con el suyo al lado, con los mismos casos que lo protegían.
- **Nombre por lo que hace**, con la convención de nombres que el proyecto ya usa (kebab-case, PascalCase para componentes, sufijos como `.schema.ts`).

## Pasos

1. **Detectar** en cada archivo del alcance lo que rompe una regla (ver *Casos*). Hecho cuando cada archivo del alcance quedó marcado como *se queda* o con la lista de piezas a separar.
2. **Separar** cada pieza a su archivo nuevo, en la misma carpeta, y actualizar cada import que apuntaba al archivo viejo para que apunte al nuevo. Si el archivo viejo era una API pública (un `index.ts` o un punto de entrada que se consume de afuera), queda como puerta con exports nombrados; si no, se borra cuando queda vacío. Hecho cuando ningún import apunta a algo que ya no está ahí.
3. **Verificar** con los comandos reales del proyecto: chequeo de tipos (`tsc --noEmit`), los tests y el build. Si hay herramienta de grafo (`madge --circular`, `dependency-cruiser`), correrla antes y después: dividir no puede agregar ciclos. Hecho cuando todo está en verde y el grafo no tiene ciclos nuevos.
4. **Reportar** en pocas líneas: archivo viejo > archivos nuevos, y los que se quedaron enteros por la regla de *familia chica*, con su motivo.

## Casos

**Varias funciones sin relación.** `utils.ts` tiene `formatearPrecio`, `calcularStock` y `enviarMail`. Son tres dominios y tres razones de cambio, entonces se separan en `formatear-precio.ts`, `calcular-stock.ts` y `enviar-mail.ts`.

**Familia chica.** `fechas.ts` tiene cinco funciones de dos líneas que formatean fechas. Comparten dominio y cambian juntas, entonces se queda entero.

**Tipo pegado a la lógica.** `item-service.ts` declara `type Item`, `ItemSchema` (zod) y `guardarItem`. Queda `item.ts` con el tipo, `item.schema.ts` con el esquema y `guardar-item.ts` con la función.

**Componente con su esquema.** `EditarItemForm.tsx` declara el esquema del formulario arriba del componente. El esquema va a `editar-item.schema.ts`, porque la validación cambia por la regla de negocio y el componente cambia por la UI.

**Envoltorio que no agrega nada.** `obtener-item.ts` solo hace `return repo.buscarItem(id)`. Separarlo crea un archivo más sin sacar complejidad de ningún lado: no se separa, y si ya vive aparte se borra y los llamadores usan `repo.buscarItem`.

**Dos componentes en un archivo.** `Tabla.tsx` exporta `Tabla` y `FilaTabla`. Si `FilaTabla` solo se usa adentro de `Tabla` y no se exporta, se queda como ayudante privado. Si se exporta, va a `FilaTabla.tsx`.
