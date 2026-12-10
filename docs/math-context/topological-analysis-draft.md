# Borrador: análisis topológico y optimización logística

> **Estado:** borrador de diseño. No define aún un algoritmo ganador, no implementa el módulo y no reporta resultados medidos. La investigación de fuentes y datasets logísticos del issue [#3](https://github.com/droidark/comercia/issues/3) sigue siendo la primera actividad matemática.

## 1. Propósito

Incorporar un **analizador topológico como módulo del motor** y permitir que sus resultados alimenten restricciones u objetivos únicamente en experimentos donde tengan una interpretación logística verificable.

El analizador debe poder trabajar sobre distintas representaciones del mismo caso logístico sin cambiar su significado. Los algoritmos de asignación, ruteo, capacidad y costo podrán consumir representaciones adecuadas a su formulación y devolver resultados a un esquema común.

## 2. Separación de conceptos

Se distinguirán tres capas:

1. **Modelo logístico canónico:** productores, clientes, pedidos, transportistas, vehículos, depósitos, capacidades, ventanas de servicio, costos y reglas económicas.
2. **Representaciones derivadas:** vistas del mismo caso como grafo tipado, grafo bipartito de asignación, red vial dirigida, multigrafo temporal, grafo ponderado o subgrafo local.
3. **Análisis y optimización:** cálculo de propiedades estructurales, generación de rutas/asignaciones y verificación independiente de resultados.

Cada transformación entre representaciones declarará qué información conserva, qué descarta y si es exacta o aproximada. Los nodos, aristas y pedidos mantendrán identificadores estables para poder rastrear cada decisión hasta los datos de entrada.

Una arista puede llevar atributos o referenciar un subgrafo que detalle opciones de transporte entre extremos. Esto no constituye por sí solo un fibrado: para usar una estructura de fibrado habría que especificar proyección, fibra y mapas de transición que satisfagan sus condiciones matemáticas.

## 3. Análisis topológico

Para cada representación, el analizador puede producir según aplique:

- Componentes conexas y alcanzabilidad dirigida entre productores y clientes.
- Puentes, puntos de articulación, cortes y rutas alternativas.
- Ciclos y redundancia estructural.
- Cambios de conectividad ante eliminación de una arista, nodo o conjunto de rutas.
- Evolución multiescala mediante una filtración declarada y, si la pregunta lo justifica, homología persistente.
- Métricas de resiliencia bajo escenarios explícitos de falla.

En un grafo no dirigido, el número de ciclos independientes del grafo se puede expresar como \(\beta_1=|E|-|V|+c\), donde \(c\) es el número de componentes conexas. Para redes logísticas dirigidas se analizarán por separado conectividad débil, conectividad fuerte y alcanzabilidad, sin interpretar automáticamente esa fórmula como capacidad de servicio.

### Interpretación de pesos y escalas

Se distinguirán parámetros con significados diferentes:

- \(\epsilon_{\text{grafo}}\): umbral usado para construir una familia de subgrafos, por ejemplo, conservar conexiones con distancia o costo menor o igual al umbral.
- \(\epsilon_{\text{objetivo}}\): límite permitido a un objetivo económico mientras se optimizan otros objetivos.

Un costo, tiempo o distancia no es automáticamente una métrica matemática: puede no cumplir simetría o desigualdad triangular. Por eso un filtro por umbral sobre aristas ponderadas se reportará como filtración definida por esos datos, sin llamarla Vietoris–Rips salvo que se cumplan y documenten sus supuestos. La completación clique solo se usará cuando la existencia de todas las aristas de un clique justifique realmente la interacción de orden superior; no se supondrá que varias rutas por pares implican una operación conjunta factible.

## 4. Cómo entra en la optimización

Sea \(x\) una decisión de asignación y ruteo. Una formulación económica multiobjetivo inicial puede expresarse como:

\[
F(x)=\bigl(C_{\text{cliente}}(x),-R_{\text{productor}}(x),
C_{\text{transporte}}(x),M_{\text{plataforma}}(x)\bigr).
\]

Las capacidades, la satisfacción de pedidos, los tiempos de servicio y las reglas de pago forman parte de las restricciones del modelo. Los resultados topológicos pueden entrar de tres maneras, que se registrarán explícitamente:

1. **Diagnóstico:** reportar cuellos de botella o desconexiones sin alterar la solución del optimizador.
2. **Restricción:** exigir, por ejemplo, conectividad o redundancia mínima bajo un conjunto de fallas definido.
3. **Objetivo:** optimizar una medida de resiliencia o accesibilidad junto con los objetivos económicos.

Una métrica topológica no será objetivo ni restricción de producción por el solo hecho de poder calcularse. La especificación del experimento debe explicar qué resultado operativo representa, cómo se mide, el umbral o preferencia de negocio, y cómo se valida. La conectividad estructural por sí sola no garantiza capacidad, tiempos de entrega ni factibilidad de rutas.

Cuando existan conflictos entre costo al cliente, ingreso del productor, costo logístico y comisión, se conservarán las alternativas no dominadas o se documentará la regla de decisión usada. No se maximizará la comisión de forma aislada sin sus límites y obligaciones de servicio.

## 5. Arquitectura propuesta del módulo

- **Entrada:** manifiesto de experimento, modelo canónico, representación seleccionada, escenarios de falla y parámetros de análisis.
- **Adaptadores:** conversiones identificables hacia las representaciones requeridas por cada analizador o solver.
- **Analizador topológico:** calcula métricas e invariantes con versión del algoritmo, parámetros y alcance documentados.
- **Solvers:** varios métodos de asignación/ruteo/capacidad/costo pueden evaluarse sobre la misma instancia cuando su formulación sea compatible.
- **Verificador independiente:** revisa factibilidad logística, costos y reglas topológicas exigidas sin confiar en el solver que produjo la solución.
- **Salida:** solución común, métricas económicas y topológicas, verificaciones, artefactos y motivos de descarte/fallo.

El manifiesto de ejecución heredará el contrato definido en [README.md](README.md): commit completo, hashes de entrada y configuración, versión de esquema, semilla, verificaciones y artefactos. Cada comparación deberá conservar la representación y el método utilizados.

## 6. Datasets candidatos y pertinencia

Ningún benchmark público identificado cubre por sí solo el ruteo, la topología vial, los pagos de productores, el costo al cliente y la comisión de ComercIA. Se propone combinar benchmarks de investigación con instancias sintéticas económicas versionadas; los datos reales del producto se añadirían solo si se autoriza su uso y tratamiento.

| Fuente | Qué permite evaluar | Adecuación / límite para ComercIA |
|---|---|---|
| [Solomon VRPTW (1987)](https://doi.org/10.1287/opre.35.2.254) | Ruteo con capacidad y ventanas de tiempo; familias con distribuciones geográficas y calendarios diferentes. | Buen punto de partida para validar factibilidad y comparar métodos de VRPTW. Las instancias clásicas son artificiales y usan distancias euclidianas; no representan por sí solas calles ni economía de mercado. |
| [CVRPLib](https://galgos.inf.puc-rio.br/cvrplib/) | Colección de instancias y soluciones conocidas de CVRP y VRPTW para comparación común. | Útil para ampliar cobertura y usar referencias de calidad. Seleccionar el conjunto según variante exacta; no mezclar sus objetivos o convenciones de distancia. |
| [Li & Lim PDPTW, SINTEF](https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/) | Recogida y entrega emparejadas con ventanas de tiempo; tamaños publicados de aproximadamente 100 a 1000 tareas; objetivo jerárquico de vehículos y después distancia. | Útil si una orden exige modelar pickup y delivery emparejados. Sus tiempos/distancias euclidianos no sustituyen una red vial real y su objetivo no incluye pagos ni comisión de plataforma. |
| [Benchmarks con tiempos dependientes del tiempo](https://arxiv.org/abs/2205.00889) | Ruteo con perfiles de velocidad y tiempos variables; instancias basadas en mapas de OpenStreetMap y datos de velocidad publicados. | Fase posterior para probar ventanas de servicio y variación de tráfico. Las matrices OD resultantes permiten evaluar ruteo, pero no necesariamente reconstruir toda la topología vial; revisar por separado la licencia y procedencia de cada componente. |
| Generador sintético de ComercIA | Costos de clientes, ingresos/costos de productor, costo de transporte, comisión, tipos de producto, compatibilidades, capacidades y escenarios de falla. | Necesario para probar la formulación económica y experimentar con topología controlada. Debe publicar esquema, unidades, rangos, semilla, reglas de generación y SHA-256. No sustituye una validación externa con datos reales. |

La descripción del benchmark clásico de Solomon detalla distintos patrones espaciales y de ventanas de tiempo. citeturn678468186search0 CVRPLib se presenta como una biblioteca de instancias y mejores soluciones conocidas para comparar métodos sobre una base común. citeturn617892230view2 Li & Lim especifica tareas emparejadas y una función objetivo jerárquica, por lo que conviene activarlo solo si esa variante coincide con el caso de uso. citeturn617892230view1 El benchmark de tiempos dependientes del tiempo usa datos viales de OpenStreetMap y perfiles de velocidad publicados, una opción más cercana a tráfico real para una etapa posterior. citeturn617892230view0

### Recomendación inicial de datos

1. **Smoke tests y verificación:** instancias pequeñas documentadas, conservando una etiqueta que indique si son instancias originales o subconjuntos derivados.
2. **Primera comparación de ruteo:** Solomon VRPTW con las convenciones de distancia, flota, capacidad y función objetivo fijadas exactamente.
3. **Comparación ampliada:** CVRPLib y, si la operación contempla recogidas y entregas emparejadas, Li & Lim PDPTW.
4. **Topología y resiliencia:** incluir una red vial explícita y escenarios reproducibles de bloqueo/falla. Las instancias basadas solo en coordenadas o matrices de distancia no bastan para afirmar que se midió resiliencia de la red vial.
5. **Economía ComercIA:** generar casos sintéticos con semilla e identidad trazable para cliente/productor/transporte/plataforma; mantener separados los resultados públicos de ruteo de los supuestos económicos.
6. **Licencias:** antes de almacenar o redistribuir instancias, registrar licencia, fuente de descarga, versión y condiciones de uso. Disponibilidad pública no se tomará como permiso automático de redistribución.

## 7. Comparación y criterios de aceptación

Por instancia, el benchmark comparará solo métodos que resuelvan la misma variante:

- Factibilidad: cada pedido asignado según sus reglas; límites de carga y ventanas de servicio satisfechos.
- Economía: componentes del costo y de la distribución monetaria reconciliados con la identidad contable del experimento.
- Topología: definiciones de conectividad, resiliencia y fallas comprobables por un validador separado.
- Rendimiento: tiempo, memoria, escalabilidad y calidad de solución, con entorno y repeticiones registradas.
- Reproducibilidad: hash de instancia, parámetros, semillas, commit, solver y versión del analizador.

Se distinguirán solución factible, óptimo probado y mejor solución encontrada bajo límite de tiempo. Una métrica topológica no compensará una asignación o una ruta inválida.

## 8. Decisiones pendientes

- Confirmar si el MVP modela entrega directa productor–cliente, recogida/entrega emparejada, hubs o una combinación.
- Precisar si el grafo topológico representa relaciones comerciales, la red vial o ambas en capas separadas.
- Escoger instancias de referencia y registrar formato, escala, convenciones y licencia.
- Definir escenarios de falla con interpretación logística y umbrales de resiliencia.
- Especificar si el análisis topológico será diagnóstico, restricción u objetivo en cada experimento.
- Documentar el generador sintético económico y la identidad SHA-256 de sus salidas.

## Fuentes preliminares para verificar en el issue #3

- Solomon, M. M. (1987). *Algorithms for the Vehicle Routing and Scheduling Problems with Time Window Constraints*. [DOI](https://doi.org/10.1287/opre.35.2.254).
- Vidal, T. (y colaboradores del benchmark). *Vehicle Routing with Time-Dependent Travel Times: Theory, Practice, and Benchmarks*. [arXiv:2205.00889](https://arxiv.org/abs/2205.00889).
- SINTEF. *Li & Lim PDPTW benchmark*. [Instancias y soluciones conocidas](https://www.sintef.no/projectweb/top/pdptw/li-lim-benchmark/).
- CVRPLib. *Vehicle Routing Problem benchmark library*. [Biblioteca y referencias](https://galgos.inf.puc-rio.br/cvrplib/).
- Ghosh, D. y colaboradores. *Topological Data Analysis for Network Resilience Quantification*. [DOI: 10.1007/s43069-021-00070-3](https://doi.org/10.1007/s43069-021-00070-3).

La bibliografía topológica y las condiciones de reutilización de datos aún requieren revisión dentro de la actividad prioritaria del issue #3. Este borrador no afirma que los datos propuestos tengan una licencia concreta ni que algún algoritmo ya haya sido validado.
