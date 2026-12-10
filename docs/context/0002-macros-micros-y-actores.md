# 0002 · Macros y micros, actores que ganan y caso café

- **Fecha:** 2026-12-10
- **Autor de la petición:** Fozz
- **Entrada anterior:** 0001-analisis-inicial.md

## Petición

> 1. Con macros y micros me refiero al alcance de la transacción, como puede en una transacción local, puede ser una transacción que incluso sea a través de otros estados.
> 2. Esto no es una decisión tomada, pero la idea salió a raíz de los problemas que han tenido los cafetaleros para vender sus productos a buen precio.
> 3. No, los tres que ganarian serían (podrían ser 4):
>    1. El productor que vendera a menor precio
>    2. El consumidor final porque obtendría producto directo a mejor precio
>    3. Nosotros al ser el que haría la conexión
>    4. El transportista a obtener una ruta gestionada y optimizada por nosotros

## Decisiones

- "Macros y micros" = alcance geográfico de la transacción: local, regional e interestatal. El modelo pasa a ser una red de dos niveles (grafos locales por región + red troncal entre hubs).
- Ganan cuatro actores: productor, consumidor final, transportista y ComercIA (comisión por conectar).
- Matiz: el productor puede vender más barato que el precio de tienda, pero debe recibir más que lo que hoy le paga el intermediario.
- Café como candidato a piloto (tentativo, no decidido).

## Cambios

- `docs/whitepaper.md`: sección *Macros y micros* reescrita con tabla de escalas; tabla de los cuatro actores en *La tensión central*; nueva sección *Caso de arranque: café* con datos de precios (Expansión, nov. 2026) y la nueva ley del café (DOF, 22 dic. 2025).

## Pendientes

- [ ] Región del piloto.
- [ ] Tipo de comprador inicial.
- [ ] Cómo cobra ComercIA.

## Prompt de continuación

Estás retomando ComercIA (ver `docs/whitepaper.md` y entradas previas en `docs/context/`). "Macros y micros" ya está definido como alcance geográfico y ganan cuatro actores. El café es el candidato a piloto. Pregunta al usuario por la región cafetalera, el tipo de comprador inicial y cómo cobraría ComercIA.
