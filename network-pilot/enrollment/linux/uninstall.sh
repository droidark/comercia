#!/usr/bin/env bash
# Rollback y limpieza del enrolamiento Linux. Idempotente.
#   sudo ./uninstall.sh            borra registro, mdm.xml y el cliente de enrolamiento
#   sudo ./uninstall.sh --purge    además desinstala cloudflare-warp y quita el repositorio
# Después, borra el dispositivo en el panel: Team & Resources > Devices,
# y revoca el service token si no lo usa otro nodo.
set -euo pipefail
[[ "$(id -u)" == 0 ]] || { echo "ejecuta como root (sudo)" >&2; exit 4; }
PURGE=0; [[ "${1:-}" == "--purge" ]] && PURGE=1

if command -v warp-cli >/dev/null 2>&1; then
  warp-cli --accept-tos disconnect >/dev/null 2>&1 || true
  warp-cli --accept-tos registration delete >/dev/null 2>&1 || true
fi
rm -f /var/lib/cloudflare-warp/mdm.xml
rm -rf /opt/axis-enroll
if [[ "$PURGE" == 1 ]]; then
  apt-get remove -y -qq cloudflare-warp >/dev/null 2>&1 || true
  rm -f /etc/apt/sources.list.d/cloudflare-client.list /usr/share/keyrings/cloudflare-warp-archive-keyring.gpg
fi
echo '{"step":"uninstalled","purge":'"$PURGE"'}'
