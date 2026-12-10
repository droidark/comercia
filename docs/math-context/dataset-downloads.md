# Descarga reproducible de datasets logísticos

> Estado: instrucciones iniciales del PR de MATH_ENGINE. El script obtiene archivos de fuentes públicas, calcula su SHA-256 local y guarda una bitácora. No extrae los archivos, no ejecuta benchmarks y no declara resultados.

## Requisitos

- Linux o macOS con Bash y curl.
- Windows: Git Bash o WSL. Un archivo Bash no corre directamente en CMD o PowerShell.
- Para registrar hashes, disponibilidad de sha256sum o shasum. El script detecta cuál existe.
- Conexión a internet.

## Ejecutar

Desde la raíz del repositorio:

~~~bash
bash scripts/download-logistics-datasets.sh --list
bash scripts/download-logistics-datasets.sh --dataset solomon
bash scripts/download-logistics-datasets.sh --dataset cvrplib-c101
bash scripts/download-logistics-datasets.sh --dataset li-lim-100
bash scripts/download-logistics-datasets.sh --dataset all
~~~

Los archivos quedan por defecto en data/raw/logistics/. Esa carpeta se ignora en Git para no versionar copias descargadas.

En Git Bash o WSL se puede elegir otra ubicación:

~~~bash
bash scripts/download-logistics-datasets.sh \
  --dataset solomon \
  --data-dir "$HOME/comercia-datasets"
~~~

Para volver a descargar un archivo que ya exista:

~~~bash
bash scripts/download-logistics-datasets.sh --dataset solomon --force
~~~

El script guarda el archivo original (ZIP o texto), sin extraerlo. Las opciones de extracción se definirán junto con los parsers para preservar el archivo fuente sin modificar.

## Datasets incluidos

| ID del script | Fuente | Peso publicado | Contenido |
|---|---|---:|---|
| solomon | [Solomon VRPTW, archivo de 100 clientes](https://vrp.dorronsoro.es/data/instances/solomon/solomon_100.zip) | 80 KB (ZIP) | Instancias clásicas de ruteo con ventanas de tiempo y capacidad. |
| cvrplib-c101 | [C101, CVRPLib](https://galgos.inf.puc-rio.br/cvrplib/index.php/en/download/instance/380) | La fuente no publica el tamaño | Una instancia de texto de 100 clientes, con capacidad y ventanas de tiempo. |
| li-lim-100 | [Li & Lim PDPTW, paquete de 100 tareas](https://www.sintef.no/contentassets/1338af68996841d3922bc8e87adc430c/pdp_100.zip) | SINTEF no publica el tamaño | Recogidas y entregas emparejadas con ventanas de tiempo. |

Se reportan únicamente los tamaños publicados por las fuentes consultadas; para los demás el script imprime el número exacto de bytes descargados.

## Bitácora e integridad

Cada observación se añade a data/raw/logistics/downloads.tsv con:

- ID y nombre de dataset.
- URL fuente.
- Fecha UTC de observación.
- Número de bytes.
- SHA-256 calculado localmente.
- Estado: descargado o existente y verificado.

El SHA-256 permite detectar si el archivo cambia entre descargas y fijar una identidad en los manifiestos de benchmark. Si la fuente no publica un checksum independiente, el hash local **no demuestra autenticidad del origen**: documenta exactamente los bytes que se obtuvieron. Conservaremos la URL y el valor SHA-256 asociado al experimento.

Los datasets y sus dependencias deben revisarse por procedencia y licencia antes de redistribuirlos o usarlos comercialmente. El script no elimina esa revisión.

## Dataset grande excluido

El benchmark de tiempos dependientes del tráfico de BonnTour pesa 5,452,745,131 bytes (aproximadamente 5.45 GB decimales) y está publicado bajo CC BY-NC 4.0. No se incluye en la opción all: requiere descarga manual y revisión de las condiciones no comerciales antes de cualquier uso relacionado con el producto. [Ficha y metadatos](https://bonndata.uni-bonn.de/catalog/datasets/10.60507/FK2/X22BKR/).

## Alcance y siguiente paso

Estas descargas alimentan la investigación del issue [#3: fundamentos y datasets logísticos](https://github.com/droidark/comercia/issues/3). Los benchmarks académicos validan variantes específicas de ruteo; no contienen por sí solos la economía de ComercIA (precio cliente, ingreso productor, costo de transporte y comisión). Esa capa requerirá instancias sintéticas propias, con generador, parámetros, semilla y hashes documentados.

Siguiente paso: verificar licencias y formatos, congelar una selección inicial de instancias y desarrollar parsers/verificadores por variante. Solomon VRPTW, CVRPLib C101 y Li & Lim PDPTW no deben compararse como si fueran la misma formulación.
