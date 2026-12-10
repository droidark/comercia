# 0003 · Región, compradores y medios de pago

- **Fecha:** 2026-12-10
- **Autor de la petición:** Fozz
- **Entrada anterior:** 0002-macros-micros-y-actores.md

## Petición

> 1. La noticia salió en Veracruz y Chiapas, así que tentativamente sería en esa zona.
> 2. Sería a ambos, consumidores finales que quieran café de calidad y también a cafeterias que tal vez puedan revender al menudeo y tengan buena utilidad.
> 3. Buena pregunta, no creo que podamos cobrar de manera directa, esta pensando en usar PayPal, CODI y esas cosas o si es factible usar tarjetas y no hay que complir muchas regulaciones, podriamos aceptarlas. En está etapa sería muy dificil aceptar efectivo y no lo veo viable.

## Decisiones

- Región tentativa: Veracruz y Chiapas.
- Compradores: consumidores finales y cafeterías, ambos desde el inicio.
- Se separan dos preguntas: cómo gana ComercIA (comisión retenida al repartir cada pago) y cómo se mueve el dinero (medios de pago).
- Medios de pago: digitales a través de un proveedor autorizado con pagos divididos (Mercado Pago, Stripe o PayPal); ComercIA no guarda saldo de usuarios para no necesitar licencia IFPE. Sin efectivo.
- Riesgo fiscal identificado: como plataforma de intermediación, ComercIA retendría 2.5% de ISR (20% sin RFC) y parte del IVA; hay que ayudar a los productores a tener RFC.

## Cambios

- `docs/whitepaper.md`: alcance del piloto en *Caso de arranque: café*; nueva sección *Cobro y medios de pago* con tabla de regulación (tarjetas, PayPal, SPEI/CoDi/DiMo, monedero propio) y obligaciones fiscales.

## Pendientes

- [ ] Porcentaje de comisión.
- [ ] Contactos con productores en la zona.
- [ ] Validar retenciones fiscales con un contador.

## Prompt de continuación

Estás retomando ComercIA (ver `docs/whitepaper.md` y `docs/context/`). El piloto tentativo es café de Veracruz y Chiapas para consumidores finales y cafeterías, con pagos digitales y comisión retenida. Falta definir el porcentaje de comisión y cómo conseguir los primeros productores.
