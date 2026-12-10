# ComercIA: instrucciones para sesiones de Claude

Antes de trabajar en este repositorio, recupera el contexto así:

1. Lee `docs/context/README.md` (formato del registro).
2. Lee **todas** las entradas de `docs/context/` en orden numérico (`0001-…`, `0002-…`, …). La última entrada tiene el estado actual y un prompt de continuación.
3. Lee `docs/whitepaper.md`, que es el documento vivo del concepto.

Reglas al hacer cambios:

- Cada actualización deja **una entrada nueva** en `docs/context/` con el siguiente número de 4 dígitos y el formato de `docs/context/README.md`. Nunca edites entradas anteriores; si algo cambió, la entrada nueva lo dice.
- Si la actualización cambia el concepto, actualiza también `docs/whitepaper.md` y menciónalo en la entrada.
- Idioma del proyecto: español.
- Todavía no hay código: la etapa actual es de análisis y diseño. No escribas código sin que el usuario lo pida.

## Catálogo de issues

Cada issue se cataloga con **una** etiqueta al inicio del título y la etiqueta de GitHub del mismo nombre, para irlos tomando por categoría:

| Etiqueta | Alcance (descripción provisional, a confirmar por el usuario) |
|---|---|
| `[MATH-GRAPH]` | Motor matemático, grafos, benchmarks y contrato de corridas. |
| `[INFRA_BACK-V.001]` | Infraestructura de backend: servicios y APIs. |
| `[INFRA_FRONT-V.001]` | Infraestructura de frontend: interfaz y clientes. |
| `[INFRA_BASE-V.001]` | Infraestructura base: entornos, datos, despliegue. |
| `[INFRA_EVENT-V.001]` | Infraestructura de eventos: mensajería y flujos asíncronos. |

- Formato del título: `[ETIQUETA] Descripción`, por ejemplo `[MATH-GRAPH] Definir contrato SHA-256 para corridas y recuperación`.
- El sufijo `V.001` es la versión de la categoría; una versión nueva se registra en una entrada de `docs/context/`.
- No se toma un issue sin catalogar: primero se le asigna su etiqueta.
