# Flujo de negocio de ComercIA

> Estado: borrador vivo. Se construye y conceptualiza por etapas; de aquí salen los issues.

## Propósito

Describir, paso a paso, cómo se mueve una venta en ComercIA: quién actúa, qué información cambia de manos y cómo se mueve el dinero. Cada paso que quede definido aquí da origen a uno o más issues, catalogados según la sección «Catálogo de issues» de [`CLAUDE.md`](../../CLAUDE.md). Los issues no se abren por adelantado: se abren conforme cada paso del flujo se construye y se conceptualiza.

El concepto del producto vive en el [whitepaper](../whitepaper.md); el motor matemático, en [`math-context`](../math-context/README.md). Este documento los conecta con la operación.

## Cómo se trabaja

1. Se describe o se ajusta un paso del flujo en este documento.
2. Cuando el paso está claro, se abre su issue con la categoría que corresponda (`MATH_ENGINE`, `BACKEND`, `FRONTEND`, `BASE` o `EVENTOS`), la versión y el siguiente número de serie, y se enlaza aquí, en la columna «Issues» del paso.
3. Cada cambio deja una entrada en [`docs/context/`](../context/README.md).

## Actores

Productor (o cooperativa), beneficio o tostador, comprador (consumidor final o cafetería), transportista y ComercIA. Fuente: whitepaper, secciones «Caso de arranque: café» y «Comisión de ComercIA».

## Flujo, primer borrador

Pasos tomados del whitepaper; ninguno está diseñado todavía.

| # | Paso | Quién actúa | Qué ocurre | Estado | Issues |
|---|---|---|---|---|---|
| 1 | Alta de productor | Productor, cooperativa, ComercIA | Registro, datos de cobro y ayuda para obtener el RFC | Por conceptualizar | |
| 2 | Publicación de oferta | Productor o tostador | Lote con cantidad, precio y clasificación mínima (taza, humedad, tipo) | Por conceptualizar | |
| 3 | Pedido | Comprador | Consumidor final (paquetes chicos) o cafetería (carga consolidada) | Por conceptualizar | |
| 4 | Emparejamiento | ComercIA (motor) | Asignación de oferta a demanda; condición: el productor recibe al menos 1.5 veces lo que le pagaría el intermediario | Por conceptualizar | |
| 5 | Transformación | Beneficio o tostador | Tostado, molido y empaque cuando el pedido lo requiere | Por conceptualizar | |
| 6 | Consolidación y ruteo | ComercIA (motor), transportista | Agrupar cargas y planear rutas locales e interestatales | Por conceptualizar | |
| 7 | Entrega | Transportista, comprador | Entrega y confirmación de recepción | Por conceptualizar | |
| 8 | Cobro y reparto | Comprador, proveedor de pagos | Un solo pago, dividido entre productor, transportista y ComercIA; comisión retenida | Por conceptualizar | |
| 9 | Retenciones y CFDI | ComercIA | Retención de ISR e IVA y emisión de CFDI como plataforma de intermediación | Por conceptualizar | |
| 10 | Pago al productor | Proveedor de pagos | Transferencia el mismo día de la entrega | Por conceptualizar | |
| 11 | Registro de datos | ComercIA | Precios, márgenes y tiempos de cada venta, para la línea base del piloto | Por conceptualizar | |

## Preguntas abiertas

- ¿En qué orden se construyen los pasos para el piloto?
- ¿Qué pasos se resuelven al inicio con hoja de cálculo y WhatsApp, y cuáles necesitan sistema desde el primer día?
