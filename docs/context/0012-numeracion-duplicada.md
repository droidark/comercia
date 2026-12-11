# 0012 · Números repetidos en el registro de contexto

- **Fecha:** 2026-12-10
- **Autor de la petición:** Octavio Esquivel Álvarez del Castillo
- **Entrada anterior:** 0010-flujo-de-negocio.md

## Petición

> agreag

(Respuesta a la propuesta de dejar una entrada que aclare las dos entradas `0008`.)

## Decisiones

- Hay dos entradas `0008`, escritas en paralelo en ramas distintas a partir de la `0007`, y no dependen una de la otra:
  - `0008-catalogo-de-issues.md` (PR #4) abre la cadena del catálogo de issues y el flujo de negocio: `0008-catalogo-de-issues` → `0009-catalogo-categorias-y-serie` → `0010-flujo-de-negocio`.
  - `0008-math-engine-debugger-react.md` (PR #6) registra el prototipo del depurador en `apps/math-engine-debugger/`.
- Orden de lectura: las dos `0008` (en cualquier orden), luego `0009` y `0010`. No se renombran: las entradas no se editan.
- El número `0011` está pedido por dos PR abiertos: #5 (`0011-descarga-datasets-logisticos.md`) y #7 (`0011-graph-engine-debugger-fullstack.md`). Esta entrada usa `0012` para no sumarse al choque.

## Cambios

- Solo esta entrada. No se modifica ninguna entrada anterior ni `docs/whitepaper.md`.

## Pendientes

- [ ] Antes de fusionar #5 y #7, renumerar la entrada de uno de ellos para que no queden dos `0011` (cada PR puede cambiar su propia entrada mientras no esté fusionado).
- [ ] Decidir una regla para evitar números repetidos; propuesta: antes de numerar, revisar también las entradas de los PR abiertos (`gh pr list` y sus archivos en `docs/context/`) y tomar el siguiente número libre.

## Prompt de continuación

Lee las entradas de `docs/context/` en orden numérico; donde un número se repite, esta entrada explica cómo se relacionan. Antes de crear una entrada, revisa también los números que usan los PR abiertos.
