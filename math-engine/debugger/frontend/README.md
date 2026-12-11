# ComercIA · Math Engine Debugger

Frontend para inspeccionar el motor matemático de ComercIA. La aplicación usa React, TypeScript, Vite, React Flow, Recharts y Lucide, y consume la API FastAPI ubicada en `../backend`.

## Estado

- La interfaz se conecta a una API de depuración; los datos y las corridas siguen siendo sintéticos y no hay solver conectado.
- Incluye exploración interactiva del grafo dirigido, filtros por clúster, selección e inspección de nodos, zoom, minimapa y arrastre.
- Muestra métricas estructurales, descomposición de la función objetivo, curva de convergencia ilustrativa, traza mock y catálogo de objetos matemáticos.
- Permite exportar un snapshot JSON de la instancia ficticia.
- Separa el mock de UI de benchmarks públicos y de futuros datos operativos.

## Ejecución local

Ejecuta la instalación y los comandos desde `math-engine/debugger/`; consulta el [README principal](../README.md).

Para generar los archivos estáticos:

```bash
npm run build
```

## Organización

- `src/data/mockExperiment.ts`: tipos, grafo y valores mock.
- `src/api.ts`: cliente tipado para FastAPI.
- `src/components/GraphCanvas.tsx`: grafo interactivo con React Flow.
- `src/App.tsx`: panel, navegación, métricas y acciones locales.
- `src/styles.css`: tema responsivo y estilos del depurador.

Las cifras y coordenadas son sintéticas y solo sirven para desarrollar la interfaz. No deben citarse como resultados experimentales.
