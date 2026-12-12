# 0022 · Investigación de red privada Axis–ComercIA

- **Fecha:** 2026-12-12
- **Autor de la petición:** Octavio
- **Entrada anterior:** 0021-protocolo-comunicacion-sesiones.md

## Petición

> Ahora está rama va estar vinculada a la creación e investigación de un servicio de VPN para conectar tanto axis como comercia y pueda escuchar kafkas mongos , Redis, frontend de cualquiera que se conecte por ese medio debe ir certificado con una clave de sesos palabras que harán un sha256

## Decisiones

- La rama y el PR #15 incorporan la investigación del servicio privado Axis–ComercIA.
- WireGuard es la base a evaluar para el plano de datos; Headscale y NetBird quedan como controladores candidatos.
- GitHub conserva el plano oficial de control y auditoría.
- Kafka, MongoDB, Redis y frontends se observan mediante adaptadores con permisos mínimos; no se crea una red plana.
- La frase de seis palabras es aleatoria, de un solo uso y exclusiva para enrolamiento.
- Su SHA-256 funciona como verificador protegido y trazable, no como clave privada, clave de sesión ni certificado.
- La identidad operativa se realiza con certificados mTLS cortos; Argon2id protege la derivación de la frase.
- No se conecta información real hasta aprobar amenazas, ACL, revocación, pruebas negativas y rollback.

## Cambios

- `CLAUDE.md`: añade reglas de seguridad para la red privada.
- `docs/collaboration/session-protocol.md`: relaciona la comunicación de sesiones con el plano VPN.
- `docs/network/axis-comercia-vpn.md`: arquitectura, contrato de seis palabras, servicios, alternativas, fases y métricas.
- PR #15: amplía el alcance y permanece como borrador.

## Pendientes

- [ ] Confirmar el modelo de amenazas.
- [ ] Definir la lista versionada de palabras y el generador CSPRNG.
- [ ] Comparar WireGuard manual, Headscale y NetBird con un benchmark reproducible.
- [ ] Definir CA/SPIFFE, duración, rotación y revocación de certificados.
- [ ] Definir tópicos, colecciones, claves/canales y endpoints sintéticos del piloto.
- [ ] Completar la prueba de comunicación entre las dos sesiones en el PR #15.
- [ ] No desplegar ni almacenar secretos mientras el diseño no sea aprobado.

## Prompt de continuación

Lee `CLAUDE.md`, el contexto completo, `docs/collaboration/session-protocol.md` y `docs/network/axis-comercia-vpn.md`. Continúa el PR #15 sin desplegar infraestructura. Primero completa la prueba de comunicación; después construye el modelo de amenazas y la matriz de ACL del piloto Axis–ComercIA. Mantén la frase de seis palabras fuera de GitHub y usa su SHA-256 solo como verificador protegido. No elijas una solución VPN sin evidencia reproducible.
