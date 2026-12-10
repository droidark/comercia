# 0010 · Contexto del flujo de negocio

- **Fecha:** 2026-12-10
- **Autor de la petición:** Octavio Esquivel Álvarez del Castillo
- **Entrada anterior:** 0009-catalogo-categorias-y-serie.md

## Petición

> ahorita los issues van a ir como se vaya construyendo y conceptualizando, se haran un de docs/context-flujo-negocio

## Decisiones

- Los issues no se abren por adelantado: se abren conforme se construye y conceptualiza el flujo de negocio, y cada uno sale de un paso del flujo.
- El flujo de negocio vive en `docs/context-flujo-negocio/README.md`.
- Con esto deja de estar pendiente el orden de las categorías: lo marca el avance del flujo.

## Cambios

- Nuevo `docs/context-flujo-negocio/README.md`: propósito, forma de trabajo, actores y un primer borrador de 11 pasos tomado del whitepaper, todos «por conceptualizar».
- `CLAUDE.md`: regla de que los issues salen del flujo de negocio.
- `docs/README.md`: enlace al flujo de negocio.
- No cambia el concepto del producto; `docs/whitepaper.md` no se modifica.

## Pendientes

- [ ] Revisar con el usuario el borrador de pasos y decidir por cuál empezar.
- [ ] Confirmar el alcance de cada categoría del catálogo.
- [ ] Siguen abiertos #2 y #3 (`MATH_ENGINE`) según la entrada 0007.

## Prompt de continuación

Lee `CLAUDE.md`, las entradas de `docs/context/` y `docs/context-flujo-negocio/README.md`. Trabaja el paso del flujo que indique el usuario: descríbelo, y cuando esté claro abre su issue con el catálogo y enlázalo en la tabla del flujo. No abras issues de pasos que no se han conceptualizado.
