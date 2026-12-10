# 0009 · Categorías del catálogo con versión y serie

- **Fecha:** 2026-12-10
- **Autor de la petición:** Octavio Esquivel Álvarez del Castillo
- **Entrada anterior:** 0008-catalogo-de-issues.md

## Petición

> ok entonces quitar lo de INFRA, BACKEND, FRONTEND, EVENTOS, BASE con Y MATH_ENGINE con su veriosn y 000 inicial mejpr seriado

## Decisiones

- Corrige la entrada 0008: se quita el prefijo `INFRA_`. Las categorías son `MATH_ENGINE` (antes `MATH-GRAPH`), `BACKEND`, `FRONTEND`, `BASE` y `EVENTOS`.
- Formato del título: `[CATEGORIA-V.001-NNN]`, con un número de serie `NNN` que empieza en `000` dentro de cada categoría y versión.
- La etiqueta de GitHub es `CATEGORIA-V.001`, sin la serie.
- Los issues existentes reciben su serie en orden de creación: #2 → `MATH_ENGINE-V.001-000`, #3 → `MATH_ENGINE-V.001-001`.
- Hipótesis: así se interpretó «con su versión y 000 inicial»; el alcance de cada categoría sigue por confirmar.

## Cambios

- `CLAUDE.md`: se reescribió la sección «Catálogo de issues» con las categorías nuevas, la versión y la serie.
- GitHub: la etiqueta `MATH-GRAPH` se renombró a `MATH_ENGINE-V.001`; las etiquetas `INFRA_*-V.001` se reemplazaron por `BACKEND-V.001`, `FRONTEND-V.001`, `BASE-V.001` y `EVENTOS-V.001`. Se renombraron #2 y #3.
- No cambia el concepto del producto; `docs/whitepaper.md` no se modifica.

## Pendientes

- [ ] Confirmar el alcance de cada categoría y en qué orden se toman.
- [ ] Siguen abiertos #2 y #3 según la entrada 0007.

## Prompt de continuación

Lee `CLAUDE.md` (sección «Catálogo de issues») y las entradas de `docs/context/`. Al abrir un issue, usa el siguiente número de serie libre de su categoría y versión (revisa los títulos con `gh issue list --state all`). Antes de tomar uno, verifica que tenga su categoría, versión, serie y etiqueta.
