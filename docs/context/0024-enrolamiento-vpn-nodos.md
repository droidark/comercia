# 0024 · Instrucciones y scripts de enrolamiento de nodos en la VPN

- **Fecha:** 2026-12-12
- **Autor de la petición:** usuario de la sesión del nodo C de Axis (`nodo-c`), en respuesta a la OBSERVATION `sha256:69ecb8e0…0484` del PR #15
- **Entrada anterior:** 0023-piloto-rest-health-dos-nodos.md

## Petición

> baja los ultmos cambios del commit 15 y haz las instucicones para enrolas a la vpn

## Decisiones

- El nodo se enrola como **headless client device** del Cloudflare One Client: un service token y `mdm.xml` en la organización técnica `lingering-moon-097c`, en modo `warp`. No se usa la vía `warp-cli connector new` de los nodos Mesh, porque la observación pide service token y la vía de dispositivo da Mesh IP también en Windows.
- Un solo cliente, `network-pilot/enrollment/client/axis_enroll.py`, sirve a Linux y a Windows:
  - pide la frase con entrada oculta y la normaliza según `axis-comercia-enrollment/v1`;
  - responde un reto con Argon2id y HMAC, así que nunca envía la frase ni su SHA-256;
  - escribe el `mdm.xml` protegido.
- Los scripts retiran las credenciales temporales al confirmar el registro, y también ante cualquier fallo (`trap` en Linux, `finally` en Windows).
- La URL del broker no se inventa. Sin ella, los scripts salen con `BLOCKED` (código 10).
- Cloudflare documenta que si `mdm.xml` falta, el registro administrado se elimina. Por eso se conserva el archivo sin las credenciales y se vuelve a verificar el registro. Si se pierde, la salida es `BLOCKED` y la decisión vuelve al usuario. Queda como prueba de R1.
- Se fija un contrato provisional del broker (`/v1/enrollments/<id>/challenge` y `/redeem`) para construirlo después contra él.
- En el panel, la política `Service Auth` va por **token concreto**, uno por nodo. Nunca se usa "cualquier service token".

## Cambios

- `network-pilot/enrollment/`:
  - `README.md`: configuración del panel, enrolamiento, verificación, rollback, limpieza y contrato provisional;
  - `enrollment.env.example`;
  - `client/` con la dependencia fijada por hashes;
  - `linux/install.sh`, `linux/uninstall.sh`, `windows/install.ps1` y `windows/uninstall.ps1`;
  - `tests/`.
- `network-pilot/README.md`: enlace al enrolamiento.

## Verificación

- `pytest`: 30/30 en `python:3.12.7-slim`.
- `shellcheck` 0.10.0 sin hallazgos y `bash -n` correcto.
- PowerShell 7.4:
  - el parser no da errores en los dos `.ps1`;
  - PSScriptAnalyzer solo da 2 avisos `PSReviewUnusedParameter`, falsos positivos porque los parámetros se usan en el ámbito del script.
- Sin broker, `install.sh` e `install.ps1` salen con 10 (`BLOCKED`).

## Pendientes

- [ ] Construir el broker `Axis Enrollment` según el contrato provisional y fijar su URL.
- [ ] Crear en `Axis- Lab` un service token por nodo y la política `Service Auth` ligada a cada uno.
- [ ] Activar en el panel la conectividad entre dispositivos (IP única, tráfico a dispositivos y Split Tunnel de `100.96.0.0/12`).
- [ ] R1: comprobar que el registro sobrevive al retirar las credenciales y medir el tiempo de revocación.
- [ ] Ejecutar `tests/` en CI.

## Prompt de continuación

Lee `network-pilot/enrollment/README.md`. Cuando existan el broker y la política `Service Auth`, enrola los dos nodos piloto con `install.sh` o `install.ps1` y publica en el PR solo la línea JSON `enrollment-report/v1`. Después ejecuta R1: registro tras retirar las credenciales, revocación y `/peer/health` en ambas direcciones.
