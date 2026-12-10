# 0008 · Catálogo de issues por etiqueta

- **Fecha:** 2026-12-10
- **Autor de la petición:** Octavio Esquivel Álvarez del Castillo
- **Entrada anterior:** 0007-contrato-sha256-investigacion-logistica.md

## Petición

> no, esos issues son con etiqueta de [MATH-GRAPH] esos se consideran, primero se manejara y pon en las reglas que los issues se catalogaran para irlos tomando con [INFRA_BACK-V.001],[INFRA_FRONT-V.001][INFRA_BASE-V.001][INFRA_EVENT-V.001]

## Decisiones

- Los issues se catalogan con una etiqueta al inicio del título y una etiqueta de GitHub del mismo nombre: `[MATH-GRAPH]`, `[INFRA_BACK-V.001]`, `[INFRA_FRONT-V.001]`, `[INFRA_BASE-V.001]` e `[INFRA_EVENT-V.001]`.
- Los issues #2 y #3 son `[MATH-GRAPH]`.
- Hipótesis: el alcance de cada categoría INFRA (backend, frontend, base, eventos) se infirió del nombre y queda por confirmar.

## Cambios

- `CLAUDE.md`: nueva sección «Catálogo de issues» con las etiquetas y el formato del título.
- GitHub: se crearon las cinco etiquetas y se renombraron y etiquetaron #2 y #3 con `[MATH-GRAPH]`.
- No cambia el concepto del producto; `docs/whitepaper.md` no se modifica.

## Pendientes

- [ ] Confirmar el alcance de cada categoría `INFRA_*` y el orden en que se toman las categorías.
- [ ] Abrir los issues de infraestructura con su etiqueta.
- [ ] Siguen abiertos #2 y #3 (`[MATH-GRAPH]`) según la entrada 0007.

## Prompt de continuación

Lee `CLAUDE.md` (sección «Catálogo de issues») y las entradas de `docs/context/`. Antes de tomar un issue, verifica que su título empiece con una etiqueta del catálogo y tenga la etiqueta de GitHub correspondiente. Pregunta al usuario en qué orden se toman las categorías `[MATH-GRAPH]` e `INFRA_*` si todavía no lo ha dicho.
