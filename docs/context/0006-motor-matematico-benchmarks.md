# 0006 · Motor matemático y benchmarks reproducibles

- **Fecha:** 2026-12-10
- **Autor de la petición:** Octavio Esquivel Álvarez del Castillo
- **Entrada anterior:** 0005-whitepaper-en-repo.md

## Petición

> Ponlo mejor en una carpeta que se llame dentro de docs/math-context ahí haremos el motor matemático en Python C++ y rust para saber cuál es el mejor que puede resolver el mejor benchmark, detectar cuellos de botella, estarán en este punto versionados como regla, trazables , con un resultados y verificaciones, métricas y comparativas acomódalo ese readme nuevo a esta carpeta, tranquen se haga graficaciones

## Decisiones

- El documento matemático vive en docs/math-context/README.md; docs/README.md queda como índice con enlaces al motor, al whitepaper y al registro de contexto.
- El alcance documenta comparaciones del motor en Python, C++ y Rust, sin declarar ganador antes de ejecutar mediciones equivalentes.
- Los benchmarks deben registrar commits, versiones, entradas o semillas, configuración, hardware, métricas crudas, verificaciones, fallos y artefactos para que cada resultado sea reproducible y trazable.
- La comparación contempla corrección y calidad de solución, rendimiento y recursos; se separan las métricas matemáticas de las métricas operativas del producto.
- Se incluyen detección de cuellos de botella por fase, análisis extremo a extremo y generación reproducible de gráficas (tiempo, memoria, speedup, percentiles, escalabilidad, calidad y perfiles).
- La organización propuesta para engine/python, engine/cpp, engine/rust y benchmarks es futura; esta actualización define el diseño documental y no implementa código ni afirma resultados medidos.
- Se mantienen diferenciados el grafo geométrico de espacios y funciones y el grafo operativo de ComercIA. No cambia el concepto del producto; por ello no se modifica docs/whitepaper.md.

## Cambios

- Se creó docs/math-context/README.md con alcance, formulación matemática inicial, familias de problemas, protocolo comparativo, criterios de aceptación, métricas, versionado, trazabilidad, análisis de cuellos de botella, plan de gráficas y ruta de trabajo.
- Se reemplazó el contenido extenso de docs/README.md por un índice que enlaza la nueva ubicación y los documentos del contexto del producto.
- No se añadieron implementaciones, dependencias, benchmarks ejecutables ni datos experimentales.

## Pendientes

- [ ] Precisar la primera carga operativa: asignación y CVRPTW, datos, función objetivo, restricciones y tamaño de instancias.
- [ ] Elegir datasets sintéticos reproducibles y definir si se usarán casos anonimizados.
- [ ] Fijar formato de manifiesto, verificador de factibilidad, solvers/librerías de referencia y criterios de aceptación.
- [ ] Implementar las versiones comparables en Python, C++ y Rust cuando se solicite iniciar el motor.
- [ ] Crear corridas versionadas y pipeline de métricas/gráficas; publicar resultados solo después de verificarlos.
- [ ] Concretar para el modelo geométrico las representaciones comunes, mapas de transporte y significado de los espacios por nodo.

## Prompt de continuación

Continúa el diseño del motor matemático de ComercIA desde docs/math-context/README.md y esta entrada. Define primero una especificación de benchmark para asignación y CVRPTW con entradas reproducibles, objetivo, restricciones, verificaciones, manifiesto de corrida y métricas/gráficas. Conserva la separación entre el grafo operativo del MVP y el modelo geométrico de investigación. No afirmes qué lenguaje gana ni reportes cifras sin corridas reproducibles. Sigue las reglas del repositorio sobre etapa de diseño y no implementes código hasta que se solicite explícitamente.
