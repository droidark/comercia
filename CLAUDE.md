# ComercIA: instrucciones para sesiones de Claude

Antes de trabajar en este repositorio, recupera el contexto así:

1. Lee `docs/context/README.md` (formato del registro).
2. Lee **todas** las entradas de `docs/context/` en orden numérico (`0001-…`, `0002-…`, …). La última entrada tiene el estado actual y un prompt de continuación.
3. Lee `docs/whitepaper.md`, que es el documento vivo del concepto.

Reglas al hacer cambios:

- Cada actualización deja **una entrada nueva** en `docs/context/` con el siguiente número libre de 4 dígitos (cuenta también los de PR abiertos, ver `docs/context/README.md`) y el formato de `docs/context/README.md`. Nunca edites entradas anteriores; si algo cambió, la entrada nueva lo dice.
- Si la actualización cambia el concepto, actualiza también `docs/whitepaper.md` y menciónalo en la entrada.
- Idioma del proyecto: español.
- Todavía no hay código: la etapa actual es de análisis y diseño. No escribas código sin que el usuario lo pida.

## Catálogo de issues

Cada issue se cataloga al inicio del título con su categoría, su versión y un número de serie, y lleva la etiqueta de GitHub de su categoría y versión:

| Categoría | Alcance (descripción provisional, a confirmar por el usuario) |
|---|---|
| `MATH_ENGINE` | Motor matemático, grafos, benchmarks y contrato de corridas. |
| `BACKEND` | Servicios y APIs. |
| `FRONTEND` | Interfaz y clientes. |
| `BASE` | Entornos, datos y despliegue. |
| `EVENTOS` | Mensajería y flujos asíncronos. |

- Formato del título: `[CATEGORIA-V.001-NNN] Descripción`, por ejemplo `[MATH_ENGINE-V.001-000] Definir contrato SHA-256 para corridas y recuperación`.
- `V.001` es la versión de la categoría; una versión nueva se registra en una entrada de `docs/context/`.
- `NNN` es el número de serie del issue dentro de su categoría y versión: empieza en `000` y sube de uno en uno, sin reutilizar números.
- Etiqueta de GitHub: `CATEGORIA-V.001` (por ejemplo `MATH_ENGINE-V.001`).
- No se toma un issue sin catalogar: primero se le asigna su categoría, versión y serie.
- Los issues se abren conforme se construye y conceptualiza el flujo de negocio, descrito en `docs/context-flujo-negocio/README.md`. No se abren por adelantado: cada issue sale de un paso del flujo y se enlaza en ese paso.
