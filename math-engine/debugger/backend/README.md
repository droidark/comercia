# Backend del depurador

API FastAPI que conecta el frontend de depuración con el motor (`../../core/`). Llegó con el PR #7, que la propuso en `graph-engine/backend/`; se reubicó aquí por la decisión de la entrada 0014.

## Estado

- `GET /api/v1/health`, `GET /api/v1/graph` y `POST /api/v1/runs` responden con datos sintéticos (`data_mode: synthetic`, `verified: false`).
- Pruebas en `tests/` con pytest. Instalación y comandos: [`../README.md`](../README.md).

## Alcance previsto

- Consultar el estado del servicio.
- Lanzar una corrida sobre una instancia y devolver su manifiesto, métricas y traza.
- Consultar corridas anteriores por su ID `sha256:` (ver issue #2 y `contracts/`).

Mientras el motor no exista, cada respuesta debe marcarse como sintética y no verificada.
