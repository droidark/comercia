# 0007 · Contrato SHA-256 e investigación logística

- **Fecha:** 2026-12-10
- **Autor de la petición:** Octavio Esquivel Álvarez del Castillo
- **Entrada anterior:** 0006-motor-matematico-benchmarks.md

## Petición

> También hay que hacer un contrato en el cual tengamos id único con sha256 para poder regresar a la versión anterior más fácil, ese sea el id cada sha vuelve el json en un cadena sha256 reproducible Para la parte matemática voy a poner como primera actividad buscar fuentes para la fundamentacion del motor y datastet que traten del problema en este caso logística abre lo sissues

## Decisiones

- Cada corrida tendrá un manifiesto JSON versionado; su ID será `sha256:<hexadecimal>` calculado sobre JSON canónico RFC 8785/JCS codificado en UTF-8, excluyendo el campo derivado `run_id`.
- El mismo manifiesto canónico produce el mismo ID. Para distinguir ejecuciones idénticas, el manifiesto incluirá un `execution_id` UUID antes del cálculo.
- El manifiesto conservará el SHA completo de Git del código, hashes de datos/artefactos, configuración, entorno, verificaciones y lineage mediante `parent_run_id` y `restores_run_id`.
- La recuperación localizará el manifiesto anterior y reconstruirá su commit, configuración y datos. Una recuperación genera un nuevo registro; no elimina ni reescribe el historial.
- La primera actividad matemática será investigar fuentes y datasets pertinentes a logística, especialmente asignación y CVRPTW, revisando procedencia, formulaciones, licencias y limitaciones.
- Se abrieron [#2: Definir contrato SHA-256 para corridas y recuperación](https://github.com/droidark/comercia/issues/2) y [#3: Investigar fundamentos y datasets para benchmarks logísticos](https://github.com/droidark/comercia/issues/3).

## Cambios

- Se amplió `docs/math-context/README.md` con el contrato de identidad, integridad y recuperación SHA-256 y se priorizó la búsqueda de fundamentos y datasets logísticos en la ruta de trabajo.
- Se abrieron dos issues en `droidark/comercia` con alcance, entregables y criterios de aceptación.
- Esta actualización no implementa el motor ni publica resultados de benchmarks; no cambia el concepto de producto ni requiere modificar `docs/whitepaper.md`.

## Pendientes

- [ ] Desarrollar el contrato en un esquema JSON y definir el verificador de hash.
- [ ] Documentar el flujo operativo para recuperar una corrida y sus artefactos.
- [ ] Investigar literatura y benchmarks de asignación, ruteo y CVRPTW.
- [ ] Comparar datasets logísticos por procedencia, licencia, estructura, escala y pertinencia para ComercIA.
- [ ] Registrar los hallazgos y elegir una primera familia de instancias reproducibles.

## Prompt de continuación

Continúa con el issue #3 como primera actividad: busca y verifica fuentes primarias sobre asignación logística, VRP/CVRPTW y datasets/benchmarks logísticos. Devuelve bibliografía anotada y una tabla comparativa de datasets que incluya licencia, procedencia, formato, escala, restricciones y pertinencia para el MVP de ComercIA. Después, concreta el manifiesto JSON de corrida según `docs/math-context/README.md`: canonicalización RFC 8785, preimagen exacta del SHA-256, esquema versionado, lineage y recuperación. No afirmes resultados de rendimiento ni ejecutes una implementación hasta que se solicite.
