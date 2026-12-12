# Protocolo de sincronización y comunicación entre sesiones

Este protocolo permite que dos o más sesiones de Claude trabajen desde computadoras distintas sin depender de memoria local ni mensajes fuera de GitHub.

## Qué significa escuchar a `main`

No significa mantener un proceso invisible o permanente. Significa sincronizar y verificar el repositorio en estos checkpoints obligatorios:

1. Inicio de sesión.
2. Antes de modificar archivos.
3. Antes de crear un commit.
4. Antes de publicar un commit.
5. Después de recibir una observación o revisión.
6. Antes de declarar terminado el trabajo.

En cada checkpoint se registra:

- `base_sha`: SHA de `origin/main`.
- `head_sha`: SHA de la rama de trabajo, si existe.
- `session_id`: identificador de la sesión.
- `node_id`: alias no sensible de la computadora.
- Fecha UTC.

Si `origin/main` cambia, la sesión debe revisar el delta antes de continuar.

## Canal oficial

El timeline del PR es el canal oficial entre sesiones. Deben registrarse:

- `READY`: la sesión está lista y declara su checkpoint.
- `OBSERVATION`: hallazgo o cambio solicitado.
- `ACK`: otra sesión confirma que leyó el evento.
- `RESOLVED`: se atendió y se aporta evidencia.
- `BLOCKED`: no se puede continuar y se explica la dependencia.
- `HANDOFF`: entrega del estado a otra sesión.

Los mensajes locales o de chat pueden ayudar, pero no sustituyen el comentario trazable del PR.

## Evento trazable v1

Cada comentario incluye este bloque JSON:

```json
{
  "schema": "comercia.session-event/v1",
  "event_id": "sha256:<64-hex>",
  "session_id": "<alias>-<AAAAMMDDThhmmssZ>",
  "node_id": "<alias-no-sensible>",
  "type": "READY|OBSERVATION|ACK|RESOLVED|BLOCKED|HANDOFF",
  "pr": 0,
  "base_sha": "<sha-completo-de-main>",
  "head_sha": "<sha-completo-o-null>",
  "reply_to": "sha256:<64-hex-o-null>",
  "created_at": "AAAA-MM-DDThh:mm:ssZ",
  "summary": "<resumen-conciso>",
  "evidence": ["<url-o-sha>"]
}
```

### Cálculo de `event_id`

1. Elimina `event_id` del objeto.
2. Serializa el JSON en UTF-8 con claves ordenadas, sin espacios innecesarios y conservando los arreglos en su orden.
3. Calcula SHA-256 sobre esos bytes.
4. Usa el resultado como `sha256:<hexadecimal-en-minúsculas>`.

El mismo contenido canónico debe producir siempre el mismo identificador.

## Prueba de comunicación entre dos sesiones

Este PR ejecuta la primera prueba:

1. **Sesión A** publica `READY` con el SHA de `main` que observó.
2. **Sesión B**, desde otra computadora, vuelve a consultar `main` y el timeline completo; publica `ACK` con `reply_to` apuntando al evento de A.
3. **Sesión B** publica una `OBSERVATION` pequeña y verificable sobre este protocolo.
4. **Sesión A** responde `ACK` y después `RESOLVED` o `BLOCKED`, ambos enlazados.
5. Cada sesión publica `HANDOFF` antes de cerrar.

## Criterios de aceptación

- Hay dos `session_id` y dos `node_id` distintos.
- Los eventos contienen SHAs completos y fechas UTC.
- Cada respuesta utiliza `reply_to`.
- Los hashes se pueden recalcular.
- La observación termina en `RESOLVED` o permanece explícitamente `BLOCKED`.
- Ninguna sesión afirma haber escuchado continuamente.
- El timeline del PR permite reconstruir el orden completo de la prueba.

## Seguridad

No publicar hostname real, IP, usuario del sistema, tokens, cookies, rutas privadas ni datos personales de la computadora.

## Relación con la red privada Axis–ComercIA

La red descrita en `docs/network/axis-comercia-vpn.md` podrá transportar telemetría y flujos autorizados entre sesiones y servicios, pero no cambia el canal oficial:

- Los eventos `READY`, `OBSERVATION`, `ACK`, `RESOLVED`, `BLOCKED` y `HANDOFF` continúan en el PR.
- Los mensajes recibidos por Kafka, MongoDB Change Streams, Redis Pub/Sub o WebSocket se consideran evidencia auxiliar y deben referenciarse desde un evento del PR.
- La pérdida de la VPN no puede borrar el historial ni impedir reconstruir decisiones.
- Cada evento de red deberá incluir un `connection_id`, identidad de carga, servicio, alcance autorizado y fecha UTC, sin incluir secretos.

