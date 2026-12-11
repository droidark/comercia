# 0016 · Mercado B2B y máquina de estados

- **Fecha:** 2026-12-11
- **Autor de la petición:** Octavio
- **Entrada anterior:** 0015-depurador-fullstack-math-engine.md

## Petición

> El readme empieza a poner lo que tarta el proyecto y como se va construyendo y cuál es el objetivo también de la máquina de estado asignar a Julio o droidark el moro de estados b2b donde se hará la puja de los precios con los actores se tiene que definir qué castores hay que son los clientes productores y transportistas donde abra una especie de puja o trading con los precios para ver quién ofrece mejores ganancias ¿cómo ves esa parte ?

## Decisiones

- El README raíz pasa de “Hola, mundo” a explicar propósito, construcción incremental, actores y estado del proyecto.
- Los actores económicos principales son comprador, productor, transportista y ComercIA; los demás participan como servicios opcionales.
- La negociación se conceptualiza como puja combinatoria restringida, no como trading financiero.
- El clearing debe considerar precio, calidad, volumen, capacidad, ruta y tiempo; no elige únicamente el menor precio.
- Se proponen estados auditables desde BORRADOR hasta LIQUIDADA, con expiración, cancelación y disputa.
- La comisión, el clearing y las transiciones se versionarán y serán trazables.
- El diseño detallado queda en el issue #10, asignado a droidark.

## Cambios

- Se reescribió `README.md` con el objetivo y la ruta de construcción de ComercIA.
- Se amplió `docs/whitepaper.md` con la formulación inicial del mercado B2B y la máquina de estados.
- Se actualizó `docs/context-flujo-negocio/README.md` con actores, puja, clearing y vínculo al issue #10.
- Se creó el issue `[EVENTOS-V.001-000]` para el diseño del motor de estados.

## Pendientes

- [ ] Definir tabla completa de estados, eventos, responsables, timeouts e invariantes — droidark, issue #10.
- [ ] Elegir y justificar el mecanismo de clearing inicial con simulaciones reproducibles.
- [ ] Definir reglas de desempate, antimanipulación y concentración.
- [ ] Mantener como primera actividad matemática la investigación de fuentes y datasets logísticos — issue #3.

## Prompt de continuación

Continúa desde la entrada 0016. Diseña el issue #10 como una máquina de estados B2B auditable: tabla de transiciones, comandos y eventos idempotentes, expiraciones, cancelación, disputa y recuperación. Formaliza después una ronda reproducible con comprador, productor y transportista, sin declarar un mecanismo ganador antes de simularlo.
