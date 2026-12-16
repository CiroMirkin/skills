# Principios

## Lo que cambia junto vive junto

Una feature es un grupo de código que sirve a un actor y cambia por una sola razón: un módulo es responsable ante un solo actor. No es "la carpeta de los componentes de items": es todo lo que cambia cuando cambia la regla de items. Si algo de eso vive en `lib`, la feature está incompleta.

Ejemplo del dolor: en un stock genérico, cambiar la regla de precios de un item obliga a tocar cinco archivos en cuatro carpetas: `actions/items/precios.ts`, `lib/items/precio.ts`, `lib/items/guardar-precio.ts`, `components/Precios/RegistroPrecios.tsx` y `schema/precio.ts`. La regla es una sola, pero los archivos están repartidos por capa técnica.

## REP, CCP y CRP

Deciden qué módulos van juntos en un componente, para features y para shared, y tiran en direcciones opuestas.

- **REP** (equivalencia entre reutilización y release): lo que se libera junto va junto. `features/items` cambia, se prueba y se publica como una cosa. Si dos archivos siempre viajan juntos, pertenecen al mismo componente.
- **CCP** (cierre común): juntar lo que cambia por las mismas razones y en los mismos momentos. Es SRP aplicado a componentes. Los cinco archivos de la regla de precios son cuatro componentes para una sola razón; para CCP son uno.
- **CRP** (reutilización común): no forzar a nadie a depender de lo que no usa. Contraejemplo: `components/index.ts` reexporta todo, entonces quien usa `Paginacion` depende de `EditarItemForm` y, a través de él, de `actions/items`. Cada cambio en el formulario obliga a revalidar al consumidor de la paginación.

Orden: si el dominio está repartido y cada cambio toca cuatro carpetas, primero CCP, aunque eso duplique algo entre features. REP y CRP pesan recién cuando el dominio es estable y aparece una segunda app o un paquete.

## ADP: sin ciclos entre componentes

Un ciclo convierte dos componentes en uno, sin la cohesión: no se pueden liberar, probar ni razonar por separado, y su costo se paga en cada cambio futuro.

Dos formas de romperlo:

- **Tercer módulo**: mover la función o el valor que ambos necesitan a un módulo que los dos usen. Es la más común en código de aplicación, y alcanza cuando lo compartido es un valor o una función pura.
- **DIP**: extraer una interfaz a un módulo de menor nivel y que los dos dependan de ella. Conviene cuando la dependencia es de comportamiento con implementaciones intercambiables (repositorio, notificador, cliente externo): la feature depende de la interfaz y la implementación vive en infraestructura. Para una función pura de una línea es ceremonia.

Otras salidas legítimas: **fusionar** los dos módulos si siempre cambian juntos (si no se puede decidir cuál va primero, son uno); **duplicar** una función chica entre features, bajo la regla de tres; **`import type`** cuando solo hace falta el tipo, sabiendo que corta la arista de ejecución y deja la de diseño.

Reparaciones falsas, que dejan el ciclo donde estaba: `import()` dinámico adentro de la función (esconde el ciclo del grafo estático; solo vale si además hay una razón real de carga diferida), `any`, `// eslint-disable` o un `require` adentro de una función.

## Ciclo aceptado y ciclo tolerado

El **aceptado** tiene una razón, una condición verificable (por ejemplo, que el módulo no ejecute nada en el tope) y un registro con ruta completa, import que lo cierra, motivo, dueño y el test o regla que lo cubre. El **tolerado** es el que nadie miró hasta que el build falló. Todo ciclo que queda después de aplicar es aceptado, con el usuario aprobándolo.

## Dirección y puerta

Tres niveles y una dirección: `app > features > shared`.

- `app` compone y conoce las features. Las rutas se quedan en `app/`.
- Las features conocen `shared`. Entre features, en un solo sentido y por la puerta.
- `shared` no conoce a nadie hacia arriba.

Cada feature expone una **puerta**, su `index.ts` con exports nombrados. Los consumidores importan de la puerta, nunca de `features/items/lib/precio`. La puerta es el contrato: dice qué es público y permite mover lo interno sin romper a nadie. Los imports internos de la feature van directo al archivo, no por la puerta.

## Shared

"Si dos lugares lo usan, va a `shared`" es la regla que produce el **cajón**: reutiliza antes de saber qué es estable, deja el código sin dueño y crea una carpeta de la que todos dependen, así que cada cambio se vuelve un release.

Un módulo es compartido de verdad si cumple las cuatro:

1. No tiene vocabulario de dominio (no dice item, lote, precio ni organización).
2. No importa una feature ni un módulo de dominio.
3. Cambia por razones técnicas: versión de una librería, regla de formato, mecanismo de autenticación.
4. Tiene una API chica que el consumidor necesita entera.

**Regla de tres** (Don Roberts, citado por Fowler en *Refactoring*): no extraer en el segundo uso. Las dos primeras copias muestran la forma y la tercera confirma que es estable. Una carpeta `shared` chica es buena señal; una que crece archivo por archivo pide revisión.

`shared` separa servidor y cliente: la infraestructura de servidor (cliente de base de datos) lleva `import 'server-only'`.
