# Axis Enrollment Broker

Continuación del contrato provisional del PR #16. Este servicio convierte seis
palabras de un solo uso en una prueba de posesión y entrega temporalmente el
service token concreto que permite registrar un nodo headless en Cloudflare One.
Cloudflare nunca recibe las palabras.

## Estado

El broker y sus pruebas locales están implementados. La prueba real permanece
`BLOCKED` hasta aprovisionar en `Axis- Lab` un service token por nodo y una
política `Service Auth` que seleccione ese token concreto.

## Seguridad del bootstrap

- Seis tokens pronunciables generados con CSPRNG.
- Espacio de 4096 tokens por posición: 72 bits para seis selecciones.
- Vigencia predeterminada de 10 minutos y máximo tres intentos.
- El SQLite guarda únicamente el verificador Argon2id cifrado con AES-256-GCM.
- El canje usa una transacción `BEGIN IMMEDIATE`: dos canjes concurrentes no
  pueden recibir el secreto.
- Las palabras se devuelven una sola vez al administrador y no se registran.

## Contrato v2: seis valores propios (0026)

Por decisión del usuario, además de las palabras generadas (v1) se aceptan **seis valores propios** en un archivo numerado `1:valor` … `6:valor`. Se normalizan con NFKC sin pasar a minúsculas; cada valor tiene de 1 a 64 caracteres, sin espacios. El admin los importa **en local**, sin red y sin imprimirlos:

```bash
python -m app.admin import --phrase-file /ruta/protegida/frase.env \
  --node-id comercia-node-b --role comercia-worker --service-token-ref node-b
# → {"schema": "axis-comercia-enrollment/v2", "enrollment_id": "enr-…", "contract_sha256": "…", "expires_at": "…"}
```

El nodo enrola con `install.sh --phrase-file` o `install.ps1 -PhraseFile`, como explica `../enrollment/README.md`. Si dos nodos usan los mismos valores, cada uno necesita **su propia** solicitud, porque cada una se consume una sola vez.

## Reglas añadidas en 0026

- **Un reto, un intento.** Cada reto se marca como usado al primer `redeem`, acierte o no. Un reto nuevo invalida el anterior.
- **Caducidad de la solicitud.** `redeem` también revisa que la solicitud no haya caducado (410 y estado `EXPIRED`).
- **Verificador cifrado.** Se borra al consumir, revocar o expirar la solicitud.
- **Política Service Auth concreta.** Cada service token del secret store lleva su `policy`, con `decision: non_identity` y que incluya **exactamente** `[{service_token: <ref>}]`. Si no, la respuesta es `503 BLOCKED`, sin entregar ni consumir. Se rechazan `any_valid_service_token`, otras acciones y políticas con más de un token.
- **Tokens desde un archivo protegido.** `AXIS_SERVICE_TOKENS_FILE` es un archivo `0600` y es la vía preferida sobre `AXIS_SERVICE_TOKENS_JSON`.
- **Solo HTTPS.** Se arranca con `python -m app.serve --cert … --key …`, que no arranca sin certificado. No hay `/docs` ni OpenAPI, y todas las respuestas llevan `Cache-Control: no-store`.
- **Dependencias fijadas.** `requirements.txt` y `requirements-test.txt` usan las versiones de `pyproject.toml` con hashes (`pip --require-hashes`).

## Configuración

```bash
export AXIS_BROKER_DB=/var/lib/axis-enrollment/broker.sqlite3
export AXIS_BROKER_ADMIN_TOKEN='<32 caracteres aleatorios o más>'
export AXIS_BROKER_MASTER_KEY='<base64url de 32 bytes>'
export AXIS_SERVICE_TOKENS_FILE=/etc/axis-enrollment/tokens.json   # 0600; forma:
#   {"node-b":{"auth_client_id":"...","auth_client_secret":"...",
#              "policy":{"decision":"non_identity","include":[{"service_token":"node-b"}]}}}
python -m app.serve --cert cert.pem --key key.pem --host <IP-privada> --port 8443
```

Los valores anteriores son secretos y se inyectan desde el entorno o un secret
store; nunca se agregan al repositorio ni a comentarios del PR.

## Flujo

1. Un administrador crea la solicitud con `POST /v1/enrollments` y recibe
   `enrollment_id` y las seis palabras una sola vez.
2. El cliente de #16 llama `/challenge` y `/redeem`.
3. El broker consume la solicitud y entrega el service token una sola vez.
4. El cliente registra WARP y ejecuta la prueba R1 descrita en #16.

## Pruebas

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e '.[test]'
pytest -q
```

Las pruebas cubren autorización administrativa, ausencia de la frase en la
persistencia, compatibilidad Argon2id/HMAC, revocación por intentos, replay,
doble canje concurrente y bloqueo de tokens no aprovisionados.

