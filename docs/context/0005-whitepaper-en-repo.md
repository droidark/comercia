# 0005 · Whitepaper y registro de contexto en el repositorio

- **Fecha:** 2026-12-10
- **Autor de la petición:** Fozz
- **Entrada anterior:** 0004-comision-y-productores.md

## Petición

> Iría en una carpeta en la raiz del repositorio llamada /docs/whitepaper.md
> Antes de que hagas la carga, quisiera que cada actualziación dejara un prompt secuencial y trackeable, para que cualquier sesión pueda obtener el contexto leyendo los md

Después, al elegir entre opciones de estructura: carpeta numerada en `docs/context/` + `CLAUDE.md` en la raíz. Y luego: "Okay, actualiza el repo".

## Decisiones

- El whitepaper vive en `docs/whitepaper.md` como documento vivo.
- Cada actualización deja una entrada numerada en `docs/context/` con petición, decisiones, cambios, pendientes y prompt de continuación.
- `CLAUDE.md` en la raíz indica a cualquier sesión leer el registro en orden antes de trabajar.
- Las entradas 0001 a 0004 reconstruyen las conversaciones previas a este commit.

## Cambios

- Nuevo `CLAUDE.md`.
- Nuevo `docs/whitepaper.md` (análisis completo hasta la entrada 0004; el diagrama del modelo de grafos se pasó a Mermaid).
- Nuevo `docs/context/README.md` con reglas y plantilla.
- Nuevas entradas `0001` a `0005`.

## Pendientes

- [ ] Definir para quién es el whitepaper (inversionistas, convocatoria pública o académica, o validación propia).
- [ ] Contactar organizaciones de productores y cafeterías.
- [ ] Validar retenciones fiscales con un contador.
- [ ] Siguiente documento sugerido: visión del producto y modelo de datos inicial (sin código).

## Prompt de continuación

Estás retomando ComercIA, una red que conecta microproductores, compradores y transportistas con optimización sobre grafos y reparte el ahorro entre productor, consumidor, transportista y ComercIA. Lee `CLAUDE.md`, todas las entradas de `docs/context/` en orden y `docs/whitepaper.md`. Estado: análisis del concepto terminado; piloto tentativo con café de Veracruz y Chiapas para consumidores finales y cafeterías; pagos digitales con comisión retenida (hipótesis 10% a 15%). Siguiente paso: preguntar al usuario para quién es el whitepaper y proponer un documento de visión y un modelo de datos inicial, sin escribir código. Registra tu trabajo como la entrada 0006.
