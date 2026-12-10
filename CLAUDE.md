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
