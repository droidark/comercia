# ComercIA · Depurador del motor matemático

Herramienta para inspeccionar el motor mientras se desarrolla: ver el grafo, las corridas, las métricas y las trazas. Reúne el frontend React/TypeScript del PR #6, una API FastAPI y pruebas unitarias (PR #7). La API actual produce únicamente respuestas sintéticas para validar la integración; todavía no ejecuta algoritmos de optimización ni publica resultados de benchmark.

- [`frontend/`](frontend/README.md): interfaz React + TypeScript.
- [`backend/`](backend/README.md): API FastAPI que servirá las corridas del motor (`../core/`) al frontend.

El frontend solo habla con el backend, y el backend solo con `core/` y los formatos de `contracts/`.
## Requisitos

- Node.js 22 o posterior y npm.
- Python 3.11 o posterior.

## Instalación

Desde `math-engine/debugger/`, crea y activa un entorno virtual de Python.

Linux o macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
npm run setup
```

Windows PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
npm run setup
```

`npm run setup` instala las dependencias npm del workspace `frontend/` y las dependencias Python declaradas en `backend/pyproject.toml`.

## Ejecución

```bash
npm run dev
```

Servicios:

- Frontend: <http://127.0.0.1:5173>
- API: <http://127.0.0.1:8000>
- OpenAPI: <http://127.0.0.1:8000/docs>

Para iniciar cada proceso por separado:

```bash
npm run dev:backend
npm run dev:frontend
```

## Verificación

```bash
npm test
npm run build
```

`npm test` ejecuta Vitest en el frontend y pytest con cobertura en FastAPI. El build valida TypeScript y genera los archivos estáticos de Vite.

## Contrato inicial de depuración

- `GET /api/v1/health`: disponibilidad y versión de la API.
- `GET /api/v1/graph`: resumen sintético del grafo.
- `POST /api/v1/runs`: ejecución sintética determinista por semilla para probar el flujo de la interfaz.

Toda respuesta de corrida incluye `data_mode: synthetic` y `verified: false`. Esta API no implementa aún el contrato SHA-256 del issue #2 ni resuelve las instancias del issue #3.

