"""Herramienta local del admin (no expone nada por red).

  python -m app.admin import --db broker.db --phrase-file C:/ruta/protegida/.env \\
      --alias comercia-node-b --role comercia-worker --token-ref tok-node-b

Lee el archivo numerado `1:valor` … `6:valor` (contrato v2) sin imprimirlo,
crea la solicitud e imprime solo `enrollment_id`, esquema y caducidad.
  python -m app.admin revoke --db broker.db --enrollment-id enr-…
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "enrollment" / "client"))

import axis_enroll as client  # noqa: E402  normalización v2 compartida con el nodo

from .core import Broker, Settings  # noqa: E402


class _NoCredentials:
    def credentials_for(self, token_ref: str) -> dict:  # el admin no entrega credenciales
        raise RuntimeError("no aplica")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    imp = sub.add_parser("import")
    imp.add_argument("--db", required=True)
    imp.add_argument("--phrase-file", required=True)
    imp.add_argument("--alias", required=True)
    imp.add_argument("--role", required=True)
    imp.add_argument("--token-ref", required=True)
    rev = sub.add_parser("revoke")
    rev.add_argument("--db", required=True)
    rev.add_argument("--enrollment-id", required=True)
    args = ap.parse_args(argv)
    try:
        broker = Broker(Settings(db_path=args.db), _NoCredentials())
        if args.cmd == "import":
            phrase = client.normalize_phrase_v2(client.read_numbered_file(args.phrase_file))
            out = broker.create(args.alias, args.role, args.token_ref, imported_phrase=phrase)
            del phrase
        else:
            out = broker.revoke(args.enrollment_id)
    except client.EnrollError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return exc.code
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
