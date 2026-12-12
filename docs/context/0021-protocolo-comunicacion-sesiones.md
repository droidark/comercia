# 0021 · Protocolo de comunicación entre sesiones de Claude

- **Fecha:** 2026-12-12
- **Autor de la petición:** Octavio
- **Entrada anterior:** 0020-diagrama-base-de-datos.md

## Petición

> Quiero que pongas una regla en Claude ! Cada sesión en cada computadora estará escuchado obligatoriamente a main, estar pendiente de cada observación y podrá poner una observación en el P.r todo debe ser tracleable quiero que hagas un P.r para hacer una prueba de comunicación entre las dos sesiones

## Decisiones

- Todas las sesiones deben sincronizarse con `main` en checkpoints obligatorios.
- El timeline del PR es el canal oficial de comunicación entre sesiones.
- Cada evento incluye sesión, alias no sensible de computadora, SHAs, fecha UTC, tipo, evidencia y relación con el evento anterior.
- El identificador del evento es un SHA-256 reproducible del JSON canónico.
- «Escuchar» no significa un proceso continuo: significa verificar `main` y el PR en puntos definidos.
- La primera prueba requiere dos sesiones y una cadena `READY → ACK → OBSERVATION → ACK → RESOLVED|BLOCKED → HANDOFF`.

## Cambios

- `CLAUDE.md`: incorpora la regla obligatoria de sincronización y respuesta a observaciones.
- `docs/collaboration/session-protocol.md`: define eventos, hash reproducible, prueba y criterios de aceptación.
- Se abre un PR dedicado para ejecutar la prueba entre dos sesiones.

## Pendientes

- [ ] Sesión A: publicar su evento `READY` en el PR.
- [ ] Sesión B: publicar `ACK` y una `OBSERVATION`.
- [ ] Sesión A: cerrar la observación con evidencia.
- [ ] Ambas sesiones: publicar `HANDOFF`.
- [ ] Confirmar que los hashes de todos los eventos son reproducibles antes de fusionar.

## Prompt de continuación

Lee `CLAUDE.md`, todas las entradas de `docs/context/` y `docs/collaboration/session-protocol.md`. Busca el PR de prueba de comunicación. Sin modificar la rama de otra sesión, registra tu `READY` o responde al último evento pendiente usando `comercia.session-event/v1`, el SHA actual de `main`, fecha UTC y un `event_id` SHA-256 reproducible. No cierres la prueba mientras quede una observación sin `RESOLVED` o `BLOCKED`.
