# 0004 · Comisión y primeros productores

- **Fecha:** 2026-12-10
- **Autor de la petición:** Fozz
- **Entrada anterior:** 0003-region-compradores-y-pagos.md

## Petición

> 1. No lo he pensado, sería averiguar la ganancia promedio de los intermediarios y sobre eso optimizar procesos para maximizar la utilidad al haber menos intermediarios
> 2. No

(Respuestas a: ¿de cuánto sería la comisión? y ¿tienes contactos con productores en la zona?)

## Decisiones

- No hay dato público confiable del margen de los intermediarios del café; sí se sabe que el productor en Chiapas recibe entre 5% y 10% del precio final, y que el mayor salto de precio está en tostar y empacar (pergamino 81 MXN/kg vs. tostado 170 a 180 MXN/kg).
- Se agrega al grafo un tipo de nodo: beneficio o tostador.
- Comisión: hipótesis de 10% a 15% del precio de venta, con la condición de que el productor reciba al menos 1.5 veces lo que le paga hoy el intermediario. Se recalibra con la línea base del piloto.
- Sin contactos en la zona: entrar por cooperativas y organizaciones que ya tuestan y venden directo, instituciones del sector, academia y cafeterías de especialidad.

## Cambios

- `docs/whitepaper.md`: nuevas secciones *Comisión de ComercIA* y *Cómo conseguir los primeros productores*; lista de decisiones actualizada.

## Pendientes

- [ ] Contactar a 2 o 3 organizaciones de productores que ya tuesten y vendan directo.
- [ ] Contactar a 3 a 5 cafeterías de especialidad.
- [ ] Definir para quién es el whitepaper.

## Prompt de continuación

Estás retomando ComercIA (ver `docs/whitepaper.md` y `docs/context/`). Ya hay hipótesis de comisión (10% a 15%) y una estrategia para conseguir productores vía cooperativas. Falta saber para quién es el whitepaper.
