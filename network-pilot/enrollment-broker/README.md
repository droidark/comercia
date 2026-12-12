# Broker Axis Enrollment

Este servicio entrega a cada nodo las credenciales temporales de **su** service token de Cloudflare One. Antes, el nodo tiene que demostrar que conoce las seis palabras de su solicitud de enrolamiento.

El servicio es FastAPI y solo sirve HTTPS. Es el broker que esperan los scripts de `../enrollment/` (PR #16).

> **Estado: piloto con Cloudflare simulado.** No se ha creado ningún service token ni política real en `Axis- Lab`. Con el secret store real, el broker responde `503 BLOCKED` si falta el token o la política. No simula éxito.

## Flujo

1. **El admin crea la solicitud.**
   - **v1:** `POST /v1/admin/enrollments` genera el `enrollment_id` y seis palabras. Las palabras se eligen al azar (CSPRNG, `secrets.choice`) de la lista `eff-short-1-v1`: 1295 palabras, unos 62 bits, fijada por SHA-256. Se muestran **una sola vez**.
   - **v2:** `python -m app.admin import --phrase-file …` importa en local los seis valores del usuario desde un archivo numerado `1:valor` … `6:valor`. Nada de eso viaja por la red y solo se imprime el `enrollment_id`.
2. **El nodo pide un reto.** Llama a `POST /v1/enrollments/<id>/challenge`. Cada reto trae su propio nonce, el salt y los parámetros Argon2id, y caduca en 60 s.
3. **El nodo responde la prueba.** Llama a `POST /v1/enrollments/<id>/redeem` con `proof = HMAC-SHA256(Argon2id(esquema|frase, salt), esquema|proof|id| ‖ nonce)`.
4. **El broker comprueba y entrega.**
   - Marca el reto como usado, porque cada reto vale una vez y un replay da 409.
   - Verifica la prueba en tiempo constante.
   - Consume la solicitud de forma atómica y devuelve `auth_client_id` y `auth_client_secret` del token concreto.
   - Borra la llave derivada y el salt.

## Estados

`CREATED → CHALLENGED → CONSUMED | EXPIRED | REVOKED`

| Regla | Valor |
|---|---|
| Caducidad de la solicitud | 10 min |
| Caducidad de un reto | 60 s |
| Intentos máximos | 3. Una prueba inválida, un replay o un reto caducado cuentan como intento. El tercero revoca la solicitud (`max-attempts`). |
| Consumo | `BEGIN IMMEDIATE` en SQLite y un lock por proceso. Dos `redeem` concurrentes no pueden consumir la misma solicitud. |
| Se guarda | salt, llave Argon2id (32 bytes, se borra al cerrar), estado, intentos y esquema. |
| Nunca se guarda ni se registra | la frase, su SHA-256, el Client Secret ni el token de admin. |

## Contrato

`contracts/enrollment-broker-v1.json` es JSON canónico: claves ordenadas, sin espacios, UTF-8. Su SHA-256 está en `contracts/enrollment-broker-v1.sha256` y la prueba `test_contrato_canonico_reproducible` lo recalcula.

```text
530b6f9e142da0b9c290d26782d3819d7438716570a321a4adb6639579d7ecba
```

### Esquemas

| Esquema | Origen de la frase | Normalización |
|---|---|---|
| `axis-comercia-enrollment/v1` | El broker genera 6 palabras de la lista. | NFKC, minúsculas, espacios simples; cada palabra `[a-z]+`. |
| `axis-comercia-enrollment/v2` | 6 valores del usuario en un archivo numerado, importados en local por el admin. Lo decidió el usuario en la entrada 0025. | NFKC **sin** minúsculas; cada valor tiene de 1 a 64 caracteres, sin espacios ni caracteres de control. |

El reto usa el esquema de la solicitud. Si el cliente pide otro, el broker responde 400.

v2 es una excepción, decidida por el usuario, a dos reglas de v1: que la frase la genere el broker y que nunca se escriba en un archivo. Para compensar, el archivo tiene que estar protegido (`0600` de root, o ACL solo para Administradores y SYSTEM) y los scripts lo **borran** al consumir la solicitud. Si dos nodos usan los mismos seis valores, cada uno necesita **su propia** solicitud (`enrollment_id` y `token_ref` distintos), porque cada solicitud se consume una sola vez.

## Política de Cloudflare

Una credencial solo se entrega si la política del token es **Service Auth** (`decision: non_identity`) e incluye **exactamente** `[{service_token: <token_ref>}]`.

La entrega se rechaza (`BLOCKED`) en estos casos:
- no existe el token;
- no existe la política;
- la política usa `any_valid_service_token`;
- la acción no es Service Auth;
- la política incluye otros tokens.

Hay dos fuentes de credenciales:
- **`SimulatedCloudflare`:** para pruebas e integración.
- **`SecretFileSource`:** para el piloto real. Lee un archivo JSON `0600` con la forma `{token_ref: {auth_client_id, auth_client_secret, policy}}`. Ese archivo lo llena el admin desde el panel y nunca se versiona.

## Arranque

```bash
python -m app.serve --cert cert.pem --key key.pem \
  --db /var/lib/axis-enrollment/broker.db \
  --secrets /etc/axis-enrollment/secrets.json \
  --admin-token-file /etc/axis-enrollment/admin.token \
  --host <IP-privada> --port 8443
```

- Sin certificado y llave, no arranca.
- No tiene `/docs` ni OpenAPI.
- Todas las respuestas llevan `Cache-Control: no-store`.
- El log de accesos está apagado.

### Importar una frase v2 (admin, en la máquina del broker)

```bash
python -m app.admin import --db /var/lib/axis-enrollment/broker.db \
  --phrase-file /ruta/protegida/frase.env --alias comercia-node-b --role comercia-worker --token-ref tok-node-b
# → {"enrollment_id": "enr-…", "scheme": "axis-comercia-enrollment/v2", "expires_at": …}
```

## Pruebas

```bash
pip install --require-hashes -r requirements.txt
pip install --require-hashes -r requirements-test.txt
pytest tests
```

Las pruebas cubren:
- lista fijada y frase CSPRNG;
- contrato reproducible;
- flujo completo con el cliente real de #16, en v1 y v2;
- normalización;
- caducidad de la solicitud y del reto;
- 3 intentos;
- replay;
- revocación;
- consumo único;
- doble `redeem` concurrente, con el mismo reto y con dos retos distintos;
- `BLOCKED` sin token o sin política concreta (no consume);
- secret store `0600`;
- Argon2id débil, tanto en el broker como en el cliente;
- URL inválida y redirecciones;
- token de admin;
- logs y respuestas sin secretos;
- archivo v2 inválido o legible por otros;
- arranque sin TLS.

## Licencia de la lista

`wordlists/eff-short-1-v1.txt` es la *EFF Short Wordlist 1* de la Electronic Frontier Foundation, licencia CC BY 3.0, sin la entrada `yo-yo`.
