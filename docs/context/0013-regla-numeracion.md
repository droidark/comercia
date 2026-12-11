# 0013 · Regla para numerar entradas sin choques

- **Fecha:** 2026-12-10
- **Autor de la petición:** Octavio Esquivel Álvarez del Castillo
- **Entrada anterior:** 0012-numeracion-duplicada.md

## Petición

> sí agrega la regla

## Decisiones

- El número de una entrada es el siguiente **libre**: se cuentan los de `main` y los de las entradas en PR abiertos.
- Si al fusionar un PR su número ya existe en `main`, se renumera su entrada antes de fusionarlo. Un número repetido que ya está en `main` no se renombra; lo explica una entrada nueva.
- Cumple el pendiente de la 0012 sobre la regla.

## Cambios

- `docs/context/README.md`: reglas del número siguiente libre y de la renumeración.
- `CLAUDE.md`: la regla de entradas remite a esa revisión de PR abiertos.
- No cambia el concepto del producto; `docs/whitepaper.md` no se modifica.

## Pendientes

- [ ] Sigue el choque de #5 y #7, que piden `0011`: según la regla, el que se fusione segundo renumera su entrada (al `0014` o al siguiente libre en ese momento).

## Prompt de continuación

Antes de crear una entrada en `docs/context/`, revisa los números de `main` y de los PR abiertos y toma el siguiente libre. Lee `docs/context/README.md` para el formato completo.
