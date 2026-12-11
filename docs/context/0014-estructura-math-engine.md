# 0014 · Estructura de math-engine

- **Fecha:** 2026-12-10
- **Autor de la petición:** Octavio Esquivel Álvarez del Castillo
- **Entrada anterior:** 0013-regla-numeracion.md

## Petición

> fusioanlo y baja los cmabios  depues quiero que hagas la estrcutura dentro delmotor matematico las subcapetras para poder preparar el front que sirva comod ebug y el back

## Decisiones

- El código del motor matemático vive en `math-engine/`, en la raíz del repositorio. El usuario lo eligió frente a usar el `graph-engine/` que propone el PR #7.
- Subcarpetas: `debugger/frontend` (interfaz de depuración), `debugger/backend` (API), `core/{python,cpp,rust}`, `contracts/`, `datasets/` y `benchmarks/{specifications,runs,plots}`.
- El depurador del PR #6 se mueve de `apps/math-engine-debugger/` a `math-engine/debugger/frontend/` sin cambiar su código; `apps/` queda vacío y se elimina.
- El PR #7 deberá reubicar su frontend y su backend FastAPI en `math-engine/debugger/` para que no haya dos raíces.
- Número: `0014`, porque `0011` lo piden #5 y #7 (regla de la 0013).

## Cambios

- Nuevo `math-engine/` con un README por carpeta, que describe su propósito y que todavía no hay código, y un `.gitignore` local.
- `apps/math-engine-debugger/` → `math-engine/debugger/frontend/` (movido con `git mv`).
- `docs/math-context/README.md`: «Organización propuesta» apunta a `math-engine/`.
- `docs/README.md`: enlace a `math-engine/`.
- No cambia el concepto del producto; `docs/whitepaper.md` no se modifica.

## Verificación

- Compilación del frontend en su nueva ruta (Docker `node:20.18.0-slim`, `npm install` y `npm run build`): **falla** con 3 errores de TypeScript en `src/App.tsx` (líneas 61, 113 y 133: tipos de `TraceEvent.level` y `ClusterId`). Son anteriores a este cambio: el código no se modificó.

## Pendientes

- [ ] Corregir los 3 errores de TypeScript del frontend (posiblemente ya resueltos en la rama del PR #7).
- [ ] Reubicar en `math-engine/debugger/` el frontend y el backend del PR #7, y renumerar su entrada `0011`.
- [ ] El PR #5 puede dejar sus manifiestos de datasets en `math-engine/datasets/`.
- [ ] Definir los esquemas de `contracts/` (issue #2) antes de conectar backend y frontend.

## Prompt de continuación

Lee `math-engine/README.md` y `docs/math-context/README.md`. Todo el código del motor va en `math-engine/`: el depurador en `debugger/frontend` y `debugger/backend`, el solver en `core/`, los esquemas en `contracts/`. No presentes como resultado real nada que venga de mocks o datos sintéticos.
