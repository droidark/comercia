# Backend del depurador

API que conecta el frontend de depuración con el motor (`core/`). Todavía no tiene código.

## Alcance previsto

- Consultar el estado del servicio.
- Lanzar una corrida sobre una instancia y devolver su manifiesto, métricas y traza.
- Consultar corridas anteriores por su ID `sha256:` (ver issue #2 y `contracts/`).

Mientras el motor no exista, cada respuesta debe marcarse como sintética y no verificada.

## Relación con el PR #7

El PR #7 propone una API FastAPI con pruebas en `graph-engine/backend/`. Por decisión del usuario (entrada 0014), ese código se reubica en esta carpeta.
