# 0008 · Prototipo React del depurador matemático

- **Fecha:** 2026-12-10
- **Autor de la petición:** Octavio Esquivel Álvarez del Castillo
- **Entrada anterior:** 0007-contrato-sha256-investigacion-logistica.md

## Petición

> Ok haz el depurador en react con thpescript m, todo mockeado con las librerías necesaria súbelo al repositorio

## Decisiones

- Se añade un prototipo de interfaz para depurar y visualizar el motor, separado del solver y de cualquier backend.
- La implementación usa React y TypeScript con Vite, React Flow para el grafo, Recharts para gráficas y Lucide para iconos.
- Toda la información de experimento se genera en mocks locales; no se conecta, carga o declara ningún dato real.
- Se mantiene la distinción entre el grafo operativo y los objetos geométricos/topológicos que el motor podrá producir; el catálogo deja visible que ciertos objetos son futuros o solo de diagnóstico.
- Los cambios se proponen en una rama y pull request para revisión; no se modifica `main` directamente.

## Cambios

- Nuevo `apps/math-engine-debugger/` con aplicación Vite/React/TypeScript.
- Paneles para vista general, explorador de grafos, algoritmos, objetos matemáticos y datasets.
- El grafo es arrastrable, seleccionable y filtrable por clúster; controles y métricas son ilustrativos.
- Añadida documentación local con instrucciones de ejecución y límites del mock.
- No se modifica `docs/whitepaper.md`: no cambia el concepto de ComercIA.

## Pendientes

- [ ] Revisar el prototipo y acordar qué métricas necesitan un contrato real con el motor.
- [ ] Definir los esquemas versionados de experimento, nodo, arista, objeto matemático, métricas y trazas.
- [ ] Conectar endpoints y eventos del backend cuando exista su contrato.
- [ ] Incorporar validaciones matemáticas reales y procedencia/licencia por dataset antes de mostrar resultados como experimentales.
- [ ] Añadir pruebas cuando se solicite establecer el flujo de validación.

## Prompt de continuación

Continúa `droidark/comercia` desde la entrada 0008 y `apps/math-engine-debugger/`. El depurador existe como prototipo UI-only en React/TypeScript, con React Flow y Recharts y datos completamente mockeados. Revisa el diseño, define los contratos con el motor matemático y conecta el backend únicamente después de acordar los esquemas. No trates métricas mock como resultados reales. Mantén la separación entre grafo operativo de logística y modelo geométrico/topológico de investigación.
