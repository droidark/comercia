# 0023 · Piloto REST health para dos nodos

- **Fecha:** 2026-12-12
- **Autor de la petición:** Octavio
- **Entrada anterior:** 0022-investigacion-red-privada-axis-comercia.md

## Petición

> Ok primero que sean dos servicios rest cliente un health a y Healt de  acuerdo al rol o el nombre de la computadora

## Decisiones

- Se implementa un único servicio FastAPI configurable y se ejecuta en dos nodos.
- Cada instancia usa un alias lógico `NODE_ID` y un `NODE_ROLE`; no lee ni publica el hostname real.
- Los nodos A y B exponen health, liveness, readiness y una comprobación del peer.
- La respuesta incluye un SHA-256 reproducible de la identidad lógica; no se usa para autenticar.
- El piloto local usa Docker Compose. La publicación por Cloudflare Mesh queda pendiente hasta completar el enrolamiento.
- No se conectan todavía Kafka, MongoDB, Redis ni frontends.

## Cambios

- `network-pilot/health-service/`: servicio FastAPI, Dockerfile y pruebas unitarias.
- `network-pilot/docker-compose.yml`: dos instancias locales A y B.
- `network-pilot/README.md`: operación local y futura prueba entre computadoras.

## Pendientes

- [ ] Ejecutar las pruebas unitarias en CI.
- [ ] Enrolar las dos computadoras en `Axis- Lab`.
- [ ] Obtener las Mesh IP sin publicarlas en comentarios.
- [ ] Definir firewall para permitir solo TCP 8000 entre los dos nodos piloto.
- [ ] Ejecutar la prueba bidireccional y guardar latencia y hashes.
- [ ] Cerrar las observaciones pendientes del PR #15.

## Prompt de continuación

Lee `CLAUDE.md`, el contexto completo, `docs/network/axis-comercia-vpn.md` y `network-pilot/README.md`. Ejecuta primero las pruebas unitarias y el Docker Compose con datos sintéticos. Después enrola dos computadoras en Cloudflare `Axis- Lab`, asigna alias y roles sin publicar hostnames ni Mesh IP, limita TCP 8000 a los dos nodos y verifica ambos `/peer/health`. Registra resultados y bloqueos como eventos trazables en el PR #15.
