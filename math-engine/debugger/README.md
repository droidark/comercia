# Depurador del motor

Herramienta para inspeccionar el motor mientras se desarrolla: ver el grafo, las corridas, las métricas y las trazas.

- [`frontend/`](frontend/README.md): interfaz React + TypeScript. Hoy funciona sola con datos mock.
- [`backend/`](backend/README.md): API que servirá las corridas del motor al frontend. Por hacer.

El frontend solo debe hablar con el backend, y el backend solo con `core/` y los formatos de `contracts/`.
