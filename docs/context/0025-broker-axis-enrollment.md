# 0025 · Broker Axis Enrollment y contrato v2 con valores propios

- **Fecha:** 2026-12-12
- **Autor de la petición:** usuario de la sesión del nodo C (`nodo-c`), tras la corrección de responsabilidad `sha256:b0dfe958…e268` del PR #16 (el broker lo implementa la sesión de oesquivel; droidark valida)
- **Entrada anterior:** 0024-enrolamiento-vpn-nodos.md

## Petición

> ya etsa la isntuccion para uqe lo tomes

> el .env con las 66 palabras tiene el numero:valor de la palabra para el enrolamiento

> esta en desktop de axis-rds checalo ya tiene los cvalores doridark o los va copiar en su propio .env

Decisión del usuario, ante la pregunta sobre el `.env`: «Contrato v2 con tus valores».

## Decisiones

- El broker usa FastAPI y solo sirve HTTPS. Los estados son `CREATED → CHALLENGED → CONSUMED | EXPIRED | REVOKED`.
- Límites: la solicitud caduca en 10 min, el reto en 60 s, y hay 3 intentos. El tercero revoca la solicitud.
- Contra el replay, cada reto se marca como usado al primer intento. Para el consumo atómico se usa `BEGIN IMMEDIATE`.
- **v1:** el broker genera las seis palabras al azar desde la lista `eff-short-1-v1` (1295 palabras, CC BY 3.0, sin `yo-yo`), fijada por SHA-256.
- **v2:** a pedido del usuario se aceptan seis valores propios en un archivo `1:valor` … `6:valor`.
  - Se normalizan con NFKC sin pasar a minúsculas.
  - El admin los importa en local, sin red y sin imprimirlos.
  - El cliente los lee de un archivo protegido y los scripts lo borran al consumir la solicitud.
  - Es una excepción documentada a dos reglas de v1: que la frase la genere el broker y que nunca se escriba en un archivo.
- El `.env` del escritorio de `axis-rdp` tiene seis valores (`1:` a `6:`) con mayúsculas, dígitos y símbolos. Ninguno se leyó ni se mostró: solo se revisó su forma. La instrucción es sacarlo del escritorio y restringir su ACL.
- Si droidark copia los mismos valores, su nodo necesita **otra** solicitud (otro `enrollment_id` y otro `token_ref`), porque cada solicitud se consume una sola vez.
- Las credenciales solo se entregan con una política Service Auth ligada **exactamente** al token del nodo. En cualquier otro caso la respuesta es `503 BLOCKED` y la solicitud no se consume.

## Cambios

- `network-pilot/enrollment-broker/`:
  - `app/core.py`, `app/credentials.py`, `app/main.py`, `app/serve.py` y `app/admin.py`;
  - la lista de palabras;
  - el contrato canónico (SHA-256 `530b6f9e…ecba`);
  - las dependencias fijadas por hashes;
  - las pruebas y el README.
- `network-pilot/enrollment/`:
  - el cliente acepta `--phrase-file` (v2);
  - `install.sh` y `install.ps1` aceptan `--phrase-file` y `-PhraseFile`, revisan permisos o ACL y borran el archivo al consumir;
  - el README tiene la sección v2.

## Verificación

- Broker: 39/39 en `python:3.12.7-slim` (Python 3.12.7). Cliente y scripts: 30/30.
- `shellcheck` 0.10.0 sin hallazgos.
- PowerShell 7.4: el parser no da errores. PSScriptAnalyzer da los 2 falsos positivos conocidos (`PSReviewUnusedParameter`).
- `linux/uninstall.sh` en Debian 12 limpio, tres veces seguidas (una normal y dos con `--purge`): `rc=0` en las tres.

## Pendientes

- [ ] Desplegar el broker con certificado y fijar su URL en `AXIS_BROKER_URL`.
- [ ] Crear en `Axis- Lab` un service token por nodo y la política Service Auth de cada uno. Cargarlos en el secret store `0600`.
- [ ] Probar los scripts en Linux y Windows reales. La prueba R1 debe establecer si el registro sobrevive al retirar las credenciales del `mdm.xml`, y medir el tiempo de revocación.
- [ ] Revisión del contrato y la seguridad por droidark, como validador secundario.
- [ ] Mover y proteger el `.env` del escritorio.

## Prompt de continuación

Lee `network-pilot/enrollment-broker/README.md` y `network-pilot/enrollment/README.md`. Despliega el broker con TLS, carga en el secret store los service tokens y políticas reales, e importa la frase v2 del archivo protegido con `python -m app.admin import`. Después enrola un nodo con `install.sh --phrase-file` o `install.ps1 -PhraseFile` y publica solo `enrollment-report/v1`. Luego ejecuta R1.
