# Motor matemático y benchmarking de ComercIA

> Estado: diseño y especificación. Este documento define cómo comparar implementaciones; todavía no reporta resultados medidos ni declara un lenguaje ganador.

## Propósito

Construir un motor matemático para evaluar, con problemas y criterios comunes, implementaciones en **Python, C++ y Rust**. La comparación debe responder qué implementación resuelve cada carga correctamente, con qué calidad y costo, y dónde aparecen sus cuellos de botella. El lenguaje por sí solo no determina el resultado: también cuentan el algoritmo, las bibliotecas, la compilación, la representación de datos y el hardware.

Los resultados deben ser reproducibles, verificables, versionados y trazables. Cada ejecución conservará entradas, configuración, versiones, métricas y artefactos. Las gráficas se generarán desde esos datos, no a partir de cifras capturadas manualmente.

## Alcance matemático y operativo

Se distinguen dos modelos conectados, pero con objetivos y benchmarks diferentes:

1. **Grafo geométrico y espacios funcionales.** Un grafo ponderado \(G=(V,E,w)\) cuyos nodos pueden llevar espacios euclidianos \(E_v\), estados \(x_v\) y representaciones \(z_v=\phi_v(x_v)\) en un espacio común \(H\). Permite estudiar distancias, agrupamiento, funciones sobre nodos, laplacianos, energía de Dirichlet, topología y operadores de geometría discreta.
2. **Grafo operativo de ComercIA.** Productores, compradores, transportistas y centros de acopio; aristas que representan asignaciones o tramos factibles y costos operativos. Para el MVP se priorizan asignación y ruteo con ventanas de tiempo (CVRPTW); el flujo de costo mínimo y otras optimizaciones se incorporarán después según la necesidad del producto.

No se mezclan sus métricas en una misma clasificación. Cada benchmark declara qué problema representa y qué resultado constituye una solución válida.

## Formulación matemática inicial

Para funciones \(f:V\to\mathbb{R}^p\), puede definirse un producto interno discreto ponderado por masas \(m_v>0\):

$$
\langle f,g\rangle_V=\sum_{v\in V}m_v f(v)^\top g(v).
$$

En un grafo no dirigido, con matriz de adyacencia ponderada \(W\), grados \(D\) y laplaciano combinatorio \(L=D-W\), la energía de Dirichlet es

$$
\mathcal{E}_G(f)=\frac12\sum_{\{u,v\}\in E}w_{uv}\|f(u)-f(v)\|^2=\frac12 f^\top Lf.
$$

Esta energía puede medir suavidad o regularizar señales y representaciones. Si los nodos tienen espacios distintos, se debe especificar cómo comparar elementos: mediante una representación común \(\phi_v:E_v\to H\) o mapas de transporte \(T_{uv}:E_u\to E_v\). No se presume que esas elecciones sean únicas ni que las coordenadas de espacios distintos sean comparables directamente.

Para agrupamiento, una formulación inicial minimiza dispersión intra-clúster, con penalizaciones opcionales de conectividad o separación. La función objetivo, sus pesos y restricciones deberán declararse por benchmark; no se fijarán sin datos y criterio de dominio.

## Familias de problemas y etapas

| Etapa | Problemas | Resultado que se compara |
|---|---|---|
| MVP operativo | Asignación bipartita; CVRPTW | Factibilidad, costo total, asignaciones y rutas |
| Evolución operativa | Flujo de costo mínimo; capacidad y hubs | Costo y factibilidad bajo restricciones declaradas |
| Núcleo geométrico | Distancias, embeddings, agrupamiento y laplaciano | Error, objetivo, calidad del agrupamiento y tiempo |
| Investigación | Homología/topología y operadores de geometría discreta | Invariantes, estabilidad y costo computacional |

Cada familia tendrá especificación propia, instancias pequeñas de referencia y cargas mayores. No se comparan algoritmos distintos como si fueran solo lenguajes distintos: se registran por separado lenguaje, algoritmo, dependencias y configuración.

## Protocolo de benchmark

1. **Mismas instancias:** entradas idénticas o generadas por el mismo generador versionado, semilla y parámetros. Guardar hash criptográfico de cada dataset.
2. **Mismas condiciones:** declarar restricciones, función objetivo, tolerancias, límites de tiempo y memoria, hardware y sistema operativo.
3. **Repetición:** ejecutar calentamiento cuando aplique y varias repeticiones medidas. Para pruebas cortas, usar al menos 30 como punto de partida; para solvers largos, fijar repeticiones y semillas antes de medir y registrar fallos o timeout.
4. **Separar fases:** medir carga/parseo, preprocesamiento, construcción de estructuras, resolución y serialización; incluir tiempo y recursos de extremo a extremo.
5. **Entorno registrado:** compilador e indicadores de compilación para C++ y Rust; intérprete, paquetes y bibliotecas nativas para Python; dependencias, CPU, núcleos, RAM, sistema operativo y límites del proceso.
6. **Comparación justa:** documentar optimizaciones, paralelismo, precisión y bibliotecas. No atribuir al lenguaje una ventaja causada por otra biblioteca o algoritmo.
7. **Incertidumbre:** publicar repeticiones, dispersión e intervalos apropiados. No elegir ganador por una medición ni ocultar errores, timeout o exceso de memoria.

## Verificación y aceptación

Una ejecución solo cuenta como válida si pasa las verificaciones de su especificación:

- Comprobar restricciones y factibilidad de la solución.
- Comparar instancias pequeñas contra soluciones exactas o una implementación de referencia cuando existan.
- Verificar invariantes matemáticos y de dominio, con tolerancias numéricas declaradas.
- Ejecutar casos límite y casos generados con semilla registrada.
- Comparar implementaciones de la misma formulación; conservar e investigar discrepancias, sin promediarlas.
- Distinguir solución factible, óptimo conocido y mejor solución encontrada bajo límite.

Para problemas heurísticos, la aceptación incluye calidad del objetivo, brecha contra referencia cuando se conozca y criterio de parada. La velocidad no compensa una solución inválida.

## Métricas

**Corrección y calidad:** factibilidad; violaciones por restricción; valor objetivo; brecha frente a óptimo o referencia; error numérico; estabilidad entre semillas.

**Rendimiento:** tiempo de pared y CPU; latencia por fase y extremo a extremo; p50/p95/p99 cuando la distribución sea relevante; throughput; tamaño de entrada y velocidad de crecimiento.

**Recursos:** memoria máxima residente; memoria asignada; iteraciones; llamadas al solver; uso de CPU y paralelismo. Medir con las mismas herramientas y anotar su sobrecosto.

**Dominio operativo:** costo logístico, distancia/ruta, kilómetros vacíos, uso de capacidad y métricas de servicio. Requieren datos y supuestos de negocio explícitos y se reportan aparte de las métricas del núcleo matemático.

## Detección de cuellos de botella

Descomponer el flujo en fases y comparar sus tiempos con el total. Usar perfiles de CPU y memoria, conteo de asignaciones, flamegraphs y medición de serialización/transferencia cuando estén disponibles. Revisar crecimiento superlineal, estructuras dispersas ineficientes, copias entre lenguajes, contención, presión de memoria y costo de inicialización.

Cada informe debe señalar evidencia reproducible, instancia y configuración afectadas, fase responsable y siguiente experimento propuesto. Un perfil de microbenchmark no demuestra por sí solo que mejorará el sistema: volver a medir extremo a extremo.

## Versionado y trazabilidad

Cada corrida tendrá un identificador inmutable y registrará como mínimo:

- Fecha UTC, ID de corrida y estado (completa, fallida, timeout o cancelada).
- Hash completo del commit y versiones del motor, algoritmo, benchmark y esquema de datos.
- Hash del dataset o generador, versión, semilla y parámetros de generación.
- Lenguaje, runtime/compilador, opciones de compilación, dependencias, hardware, sistema operativo y límites de recursos.
- Objetivo, restricciones, tolerancias y criterios de aceptación.
- Métricas crudas por repetición, resumen estadístico, verificaciones y motivo de fallo.
- Referencias a logs, perfiles y gráficas producidas.

Los resultados publicados no se sobrescriben. Una corrección o rerun crea otro registro y, si corresponde, referencia el ID anterior como reemplazado. Así se reconstruye qué código produjo cada cifra.

## Contrato de identidad, integridad y recuperación

Cada corrida se representa con un manifiesto JSON versionado. Su ID se calcula sobre el contenido canónico del manifiesto:

1. Construir el objeto de manifiesto con todos los campos de identidad y trazabilidad, excepto el campo derivado `run_id`.
2. Canonicalizarlo según JSON Canonicalization Scheme (RFC 8785) y codificarlo como UTF-8, sin añadir salto de línea.
3. Calcular SHA-256 de esos bytes. El identificador se expresa como `sha256:<64 caracteres hexadecimales en minúscula>`.

El mismo manifiesto produce siempre el mismo ID. Si dos ejecuciones deben distinguirse aunque compartan código, datos y configuración, cada intento incluirá un `execution_id` UUID distinto antes de calcular el hash. El hash no se calculará sobre JSON con formato libre: el contrato fija la canonicalización para evitar diferencias por espacios, orden de claves o serialización numérica. No se incluye `run_id` en el propio contenido hasheado para evitar una definición circular.

Campos mínimos del manifiesto:

- `schema_version`, `execution_id`, `created_at_utc`, `parent_run_id` y, para una recuperación, `restores_run_id`.
- Hash completo del commit Git del código (`code_commit`), versión del algoritmo y configuración.
- SHA-256 del dataset de entrada, esquema/generador y semilla, más límites y tolerancias.
- Entorno de ejecución, resultados, verificaciones y hashes SHA-256 de cada artefacto de salida.
- El `run_id` derivado del hash del manifiesto canónico.

El hash del manifiesto identifica esa corrida; el hash del commit identifica una revisión del código. Se conservan ambos: el ID SHA-256 no sustituye la historia Git. Antes de aceptar una corrida, el verificador vuelve a canonicalizar y hashear el manifiesto, valida el esquema y comprueba los hashes de datos y artefactos. Los manifiestos y resultados son append-only: una nueva medición o corrección crea otro ID y no sobrescribe el anterior.

Para recuperar una versión previa, localizar el manifiesto por `run_id`, comprobar sus hashes y consultar el commit `code_commit`, la configuración y el dataset registrados. La recuperación crea una nueva operación que señala `restores_run_id`; no borra corridas posteriores ni reescribe la historia. El destino de recuperación debe poder reconstruirse con los artefactos conservados y permisos disponibles.

## Gráficas y reportes

Generar gráficas reproducibles desde registros estructurados (CSV/JSON u otro formato documentado), conservando datos de origen, versión del generador y unidades. El reporte debe poder mostrar:

- Tiempo y memoria contra tamaño de instancia.
- Speedup respecto a una referencia explícita.
- Calidad/objetivo contra tiempo y frontera de Pareto cuando haya varios criterios.
- Distribuciones y percentiles de latencia.
- Escalabilidad al variar tamaño de entrada y paralelismo.
- Tiempo por fase y perfiles de cuellos de botella.

Guardar SVG y/o PNG junto a los datos que los generan. Las gráficas identifican lenguaje, algoritmo, commit, instancia y configuración; no unir series que no sean comparables.

## Organización propuesta

El código del motor vive en [`math-engine/`](../../math-engine/README.md) (entrada 0014); este documento conserva el marco matemático y el protocolo. La estructura es una guía para las etapas futuras; no implica que el motor o los scripts ya estén implementados:

    math-engine/
    ├── debugger/
    │   ├── frontend/          # interfaz de depuración (React + TypeScript, mock)
    │   └── backend/           # API entre el depurador y el motor
    ├── core/
    │   ├── python/
    │   ├── cpp/
    │   └── rust/
    ├── contracts/             # esquemas JSON y contrato SHA-256 de corridas
    ├── datasets/              # manifiestos, procedencia y licencias
    └── benchmarks/
        ├── specifications/    # problemas, datos, métricas y aceptación
        ├── runs/              # manifiestos inmutables de ejecuciones
        └── plots/             # gráficas y reportes comparativos

Los datos voluminosos pueden almacenarse fuera del repositorio; este conservará manifiestos, hashes, configuración y enlaces durables. No incluir datos sensibles del piloto sin autorización y revisión.

## Ruta de trabajo

La primera actividad será fundamentar el motor y el benchmark logístico mediante fuentes técnicas/académicas y datasets documentados, revisando su pertinencia, licencia, estructura, restricciones y métricas posibles.

1. Identificar literatura primaria sobre asignación, ruteo con ventanas de tiempo y evaluación de optimizadores logísticos; registrar qué problema formaliza cada fuente.
2. Buscar datasets logísticos adecuados para prototipos/benchmarks y documentar procedencia, licencia, esquema, escala, restricciones y limitaciones. Separar datos sintéticos de datos reales.
3. Cerrar especificaciones y casos de referencia para asignación y CVRPTW del MVP.
4. Elegir instancias reproducibles; definir el manifiesto JSON canónico, el ID SHA-256, el verificador de factibilidad y métricas comunes.
5. Crear implementaciones equivalentes en Python, C++ y Rust y una referencia correcta para instancias pequeñas.
6. Ejecutar campañas comparables, analizar perfiles y generar gráficas automáticamente.
7. Optimizar cuellos de botella demostrados por perfiles y repetir corridas con nuevos commits.
8. Incorporar problemas geométricos y topológicos conforme se definan preguntas de investigación.
## Decisiones pendientes

- Primera carga de asignación y CVRPTW, función objetivo y restricciones.
- Instancias iniciales, rangos de escala y uso de datos sintéticos o anonimizados.
- Solvers y bibliotecas de referencia por lenguaje, con licencias y versiones.
- Métricas y umbrales de aceptación para producto y experimentos matemáticos.
- Formato de manifiestos, almacenamiento de artefactos y herramienta de gráficas.
- Representaciones \(\phi_v\), mapas \(T_{uv}\), dimensiones y significado de los espacios \(E_v\).

## Referencias

La bibliografía y las fuentes de implementación se añadirán con las especificaciones concretas, tras verificarlas. Este documento propone un marco inicial; no afirma resultados empíricos ni una elección final de métodos, lenguajes o solvers.
