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

## Configuración

```bash
export AXIS_BROKER_DB=/var/lib/axis-enrollment/broker.sqlite3
export AXIS_BROKER_ADMIN_TOKEN='<32 caracteres aleatorios o más>'
export AXIS_BROKER_MASTER_KEY='<base64url de 32 bytes>'
export AXIS_SERVICE_TOKENS_JSON='{"node-a":{"auth_client_id":"...","auth_client_secret":"..."}}'
uvicorn app.main:create_app --factory --host 127.0.0.1 --port 8200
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

