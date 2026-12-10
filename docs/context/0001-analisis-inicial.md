# 0001 · Análisis inicial del concepto

- **Fecha:** 2026-12-10
- **Autor de la petición:** Fozz
- **Entrada anterior:** ninguna

## Petición

> El repositorio está vacio, antes de escribir algo, quiero que me ayudes a analizar estas ideas de que más o menos puede ComercIA
> - Quitar intermediarios
> - Teoria de grafos para hacer la mejor conexion entre clientes, proveedores y lineas de transporte
> - La optimización debe lelgar a tal punto que las ganancias deben ser para las tres partes (productor, consumidor e intermediarios)
> - Las ganancias deben ser dinámicas
> - Manejar dinamicamente de macros y micros
> - Debe estar preaprada apra escalamiento
> - El procesamiento de datos sería lo que escale.
> - Los datos serían mi materia prima
> - Ejemplo: En una investigación se hace un whitepaper con resultados donde constrastas todo.
> - La app se va a llamar ComercIA

## Decisiones

- ComercIA se define como una red de abasto que optimiza sobre grafos la conexión entre productores, compradores y transportistas y reparte el ahorro generado.
- "Quitar intermediarios" se reformula como quitar la reventa que no agrega valor; transporte y acopio se conservan y se pagan por su servicio.
- Modelo técnico: red de flujo. Fases: emparejamiento + CVRPTW en el piloto, flujo de costo mínimo después, optimización completa al final.
- Reparto: medir el excedente frente a la cadena actual; piloto con porcentajes fijos y precio piso; Shapley solo como referencia analítica.
- Datos: primero para uso interno y para devolver valor a los usuarios; nada de venta de datos individuales.
- Escalabilidad: asset-light, crecer región por región, optimización por lotes, nada de microservicios ni tiempo real al inicio.
- Lecciones de Frubana, Twiga y Jüsto: no operar logística propia con capital de riesgo antes de tener margen por pedido.

## Cambios

- Se creó el documento de análisis (después volcado a `docs/whitepaper.md`) con las secciones: resumen, ideas una por una, tensión central, modelo de grafos, reparto dinámico, datos, escalabilidad, plataformas comparables y diseño del whitepaper como experimento.

## Pendientes

- [ ] Definir "macros y micros".
- [ ] Definir quién es el tercer actor que gana.
- [ ] Elegir producto y región del piloto.

## Prompt de continuación

Estás retomando ComercIA, una plataforma para conectar microproductores, compradores y transportistas usando teoría de grafos. Lee `docs/whitepaper.md`. Ya existe un análisis crítico de las ideas iniciales. Pregunta al usuario qué significa "macros y micros", quién es el tercer actor que gana y con qué producto y región arrancaría el piloto, y actualiza el whitepaper con sus respuestas.
