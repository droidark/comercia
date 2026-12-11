# ComercIA · Math Engine Debugger

Prototipo de frontend para inspeccionar el motor matemático de ComercIA. La aplicación usa React, TypeScript, Vite, React Flow, Recharts y Lucide.

## Estado

- Interfaz y estado completamente mockeados; no hay API ni solver conectado.
- Incluye exploración interactiva del grafo dirigido, filtros por clúster, selección e inspección de nodos, zoom, minimapa y arrastre.
- Muestra métricas estructurales, descomposición de la función objetivo, curva de convergencia ilustrativa, traza mock y catálogo de objetos matemáticos.
- Permite exportar un snapshot JSON de la instancia ficticia.
- Separa el mock de UI de benchmarks públicos y de futuros datos operativos.

## Ejecución local

```bash
npm install
npm run dev
```

Para generar los archivos estáticos:

```bash
npm run build
```

## Organización

- `src/data/mockExperiment.ts`: tipos, grafo y valores mock.
- `src/components/GraphCanvas.tsx`: grafo interactivo con React Flow.
- `src/App.tsx`: panel, navegación, métricas y acciones locales.
- `src/styles.css`: tema responsivo y estilos del depurador.

Las cifras y coordenadas son ficticias y solo sirven para desarrollar la interfaz. No deben citarse como resultados experimentales.
