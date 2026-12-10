#!/usr/bin/env bash
set -Eeuo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "${SCRIPT_DIR}/.." && pwd)"
DATA_DIR="${DATA_DIR:-${REPO_ROOT}/data/raw/logistics}"
DATASET="all"
FORCE=0

usage() {
  cat <<'USAGE'
Uso:
  bash scripts/download-logistics-datasets.sh [opciones]

Opciones:
  --dataset all|solomon|cvrplib-c101|li-lim-100
  --data-dir RUTA   Directorio de salida (o define DATA_DIR)
  --force           Vuelve a descargar aunque el archivo exista
  --list            Muestra los conjuntos disponibles
  --help            Muestra esta ayuda

El script descarga archivos originales; no los extrae ni los agrega a Git.
Funciona en Linux, macOS y Windows mediante Git Bash o WSL.
USAGE
}

list_datasets() {
  cat <<'DATASETS'
solomon       Solomon VRPTW, paquete de instancias para 100 clientes (~80 KB ZIP)
cvrplib-c101  Instancia C101 individual de CVRPLib (texto; tamaño no publicado)
li-lim-100    Li & Lim PDPTW, paquete de 100 tareas (ZIP; tamaño no publicado)
DATASETS
}

sha256_file() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | awk '{print $1}'
  elif command -v shasum >/dev/null 2>&1; then
    shasum -a 256 "$1" | awk '{print $1}'
  else
    printf 'Error: se requiere sha256sum o shasum para registrar integridad.\n' >&2
    return 1
  fi
}

download_one() {
  local dataset_id="$1"
  local filename="$2"
  local url="$3"
  local target="${DATA_DIR}/${filename}"
  local temp="${target}.part.$$"
  local status="downloaded"
  local bytes
  local digest
  local observed_utc
  local manifest="${DATA_DIR}/downloads.tsv"

  mkdir -p "$DATA_DIR"

  if [[ -f "$target" && "$FORCE" -eq 0 ]]; then
    status="verified-existing"
    printf 'Ya existe; se conserva: %s\n' "$target"
  else
    printf 'Descargando %s\n' "$dataset_id"
    if ! curl --fail --location --retry 3 --output "$temp" "$url"; then
      rm -f "$temp"
      printf 'Error al descargar %s desde %s\n' "$dataset_id" "$url" >&2
      return 1
    fi
    mv -f "$temp" "$target"
  fi

  bytes="$(wc -c < "$target" | tr -d '[:space:]')"
  digest="$(sha256_file "$target")"
  observed_utc="$(date -u '+%Y-%m-%dT%H:%M:%SZ')"

  if [[ ! -f "$manifest" ]]; then
    printf 'dataset_id\tfilename\tsource_url\tobserved_utc\tbytes\tsha256\tstatus\n' > "$manifest"
  fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
    "$dataset_id" "$filename" "$url" "$observed_utc" "$bytes" "$digest" "$status" >> "$manifest"

  printf 'Listo: %s (%s bytes)\nSHA-256: %s\n' "$target" "$bytes" "$digest"
}

while (($#)); do
  case "$1" in
    --dataset)
      [[ $# -ge 2 ]] || { usage >&2; exit 2; }
      DATASET="$2"
      shift 2
      ;;
    --data-dir)
      [[ $# -ge 2 ]] || { usage >&2; exit 2; }
      DATA_DIR="$2"
      shift 2
      ;;
    --force)
      FORCE=1
      shift
      ;;
    --list)
      list_datasets
      exit 0
      ;;
    --help|-h)
      usage
      exit 0
      ;;
    *)
      printf 'Opción desconocida: %s\n' "$1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

command -v curl >/dev/null 2>&1 || {
  printf 'Error: instala curl y vuelve a ejecutar el script.\n' >&2
  exit 1
}

case "$DATASET" in
  all|solomon|cvrplib-c101|li-lim-100) ;;
  *)
    printf 'Dataset desconocido: %s\n' "$DATASET" >&2
    usage >&2
    exit 2
    ;;
esac

if [[ "$DATASET" == "all" || "$DATASET" == "solomon" ]]; then
  download_one \
    "solomon-vrptw" \
    "solomon_100.zip" \
    "https://vrp.dorronsoro.es/data/instances/solomon/solomon_100.zip"
fi

if [[ "$DATASET" == "all" || "$DATASET" == "cvrplib-c101" ]]; then
  download_one \
    "cvrplib-c101" \
    "C101.txt" \
    "https://galgos.inf.puc-rio.br/cvrplib/index.php/en/download/instance/380"
fi

if [[ "$DATASET" == "all" || "$DATASET" == "li-lim-100" ]]; then
  download_one \
    "li-lim-pdptw-100" \
    "pdp_100.zip" \
    "https://www.sintef.no/contentassets/1338af68996841d3922bc8e87adc430c/pdp_100.zip"
fi
