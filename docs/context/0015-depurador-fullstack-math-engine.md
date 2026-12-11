# 0015 · Depurador full stack del motor matemático

- **Fecha:** 2026-12-10
- **Autor de la petición:** Octavio Esquivel Álvarez del Castillo
- **Entrada anterior:** 0014-estructura-math-engine.md

## Petición

> Sobre el lindo Pr donde definimos del front de debugeo haz que se instale el npm con las librerías necesarias para hacer el Fronton, fastapi en en el back debugeo prueba todo sobre la capte de graph-engine y que al correr se hagan las pruebas y untitarias uvicorn fast api y las librerías necesarias

## Decisiones

- El prototipo del PR #6 se mueve a `graph-engine/frontend/` y queda acompañado por `graph-engine/backend/`.
- FastAPI y Uvicorn exponen salud, un resumen de grafo y una corrida sintética para probar el contrato de integración.
- Las respuestas sintéticas se identifican explícitamente con `data_mode: synthetic` y `verified: false`; no se presentan como resultados matemáticos ni benchmarks.
- npm workspaces centraliza las dependencias del frontend y los comandos de desarrollo, pruebas y build desde `graph-engine/`.
- Vitest verifica el cliente HTTP; pytest y TestClient verifican la API, validaciones y el carácter sintético de las respuestas.
- GitHub Actions ejecuta instalación reproducible, pruebas de frontend/backend y build.

## Cambios

- Se movió `apps/math-engine-debugger/` a `graph-engine/frontend/`.
- Se añadió la API en `graph-engine/backend/`, su `pyproject.toml` y pruebas unitarias.
- Se añadieron el cliente de API del frontend, pruebas Vitest y el estado visual de conexión.
- Se añadieron comandos comunes en `graph-engine/package.json`, documentación de Linux/macOS/Windows y el workflow `graph-engine.yml`.

## Reubicación en math-engine (antes de fusionar)

Esta entrada se escribió como `0011` con el código en `graph-engine/`. Antes de fusionar el PR #7, a petición del usuario («sí, reubica el PR #7»):

- Se renumeró a `0015` según la regla de la 0013: el `0011` lo pide también el PR #5, y `main` ya llegaba a la `0014`.
- Todo `graph-engine/` pasó a `math-engine/debugger/` (decisión de la 0014): `frontend/`, `backend/`, `package.json`, `package-lock.json` y `.gitignore`. Su README se fusionó con `math-engine/debugger/README.md`.
- El frontend de esta rama reemplaza al que `main` había movido a `math-engine/debugger/frontend/`.
- El workflow se renombró a `.github/workflows/math-engine-debugger.yml` y apunta a `math-engine/debugger/`.
- Nombres: el servicio pasa de `graph-engine-debugger` a `math-engine-debugger`; los paquetes, a `comercia-math-engine-debugger` (npm) y `comercia-math-engine-debugger-api` (Python).
- Las rutas `graph-engine/` que aparecen arriba en esta entrada son las originales; la ubicación vigente es `math-engine/debugger/`.

## Pendientes

- [ ] Implementar el contrato SHA-256 del issue #2 en manifiestos reales.
- [ ] Completar la investigación y selección de datasets del issue #3 antes de integrar benchmarks.
- [ ] Sustituir la corrida sintética por adaptadores versionados cuando exista el primer solver.
- [ ] Versionar el esquema de eventos y persistencia antes de almacenar corridas.

## Prompt de continuación

Continúa desde `math-engine/debugger/`. Verifica primero `npm test` y `npm run build`. Mantén explícita la separación entre datos sintéticos y resultados reproducibles. La primera actividad matemática sigue siendo el issue #3 sobre fuentes y datasets logísticos; después implementa el contrato SHA-256 del issue #2 antes de persistir corridas reales.

