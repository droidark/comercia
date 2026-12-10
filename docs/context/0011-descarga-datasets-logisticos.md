# 0011 · Descarga trazable de datasets logísticos

- **Fecha:** 2026-12-10
- **Autor de la petición:** Octavio Esquivel Álvarez del Castillo
- **Entrada anterior:** 0010-contexto-flujo-de-negocio.md

## Petición

> pon las instrucciones del P:r en MATH-ENGINE y su P:R relacionado para ir construyendo un archivo bash parfa windowds y linux para bajar los dataset dene estar en una capeta de scripts para hacer el descargado los datasets

## Decisiones

- El trabajo se cataloga como MATH_ENGINE y se relaciona con el issue [#3: fundamentos y datasets logísticos](https://github.com/droidark/comercia/issues/3); no sustituye ni cierra la investigación.
- El descargador será Bash para Linux/macOS y Windows mediante Git Bash o WSL; CMD y PowerShell nativos quedan fuera del alcance de un archivo Bash.
- El script descargará Solomon VRPTW, CVRPLib C101 y Li & Lim PDPTW de fuentes fijadas en el código, guardará los originales en data/raw/logistics/ y registrará URL, fecha UTC, bytes y SHA-256 en downloads.tsv.
- Se ignoran los datos descargados en Git. El hash local permite fijar e identificar los bytes descargados; sin checksum independiente publicado por la fuente, no prueba autenticidad del origen.
- El benchmark BonnTour de aproximadamente 5.45 GB y licencia CC BY-NC no se incluye en la opción all; requiere revisión de licencia y descarga expresa.
- Las licencias y condiciones de redistribución de los conjuntos pequeños siguen pendientes de revisión dentro del issue #3.
- No cambia el concepto del producto ni el whitepaper; el repositorio sigue distinguiendo variantes de ruteo y no afirma resultados de benchmark.

## Cambios

- Se agregó scripts/download-logistics-datasets.sh con selección de conjuntos, ubicación configurable, opción de forzar descarga y bitácora SHA-256.
- Se agregó docs/math-context/dataset-downloads.md con instrucciones para Linux, Git Bash y WSL, fuentes, tamaños publicados y limitaciones.
- Se agregó .gitignore para excluir data/raw/logistics/.
- Se documenta el trabajo en una rama MATH_ENGINE y se prepara un PR relacionado con el issue #3.

## Pendientes

- [ ] Revisar licencias/procedencia de Solomon, CVRPLib C101 y Li & Lim antes de redistribuirlos.
- [ ] Verificar el script en Linux y Windows Git Bash/WSL cuando el usuario solicite ejecución/verificación.
- [ ] Definir extracción, parsers y verificadores por variante de dataset.
- [ ] Añadir un generador sintético económico de ComercIA con semilla, parámetros y hash.
- [ ] Continuar la investigación primaria del issue #3 y comparar formulaciones, convenciones y soluciones conocidas.

## Prompt de continuación

Lee CLAUDE.md, las entradas de docs/context/ en orden, el whitepaper y docs/math-context/README.md. Continúa el issue #3: verifica fuentes y licencias, conserva separadas las variantes de Solomon/CVRPLib y Li & Lim, y define parsers/verificadores solo después de fijar sus formatos. Revisa scripts/download-logistics-datasets.sh y docs/math-context/dataset-downloads.md; no declares que fue probado en Windows o Linux sin ejecutar la verificación en cada entorno. Los archivos descargados quedan fuera de Git y se identifican con SHA-256; no interpretes el hash local como autenticidad del origen. No reportes resultados de benchmark sin corridas reproducibles.
