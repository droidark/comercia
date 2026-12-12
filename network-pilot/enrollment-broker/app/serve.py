"""Arranque del broker: solo HTTPS. Sin certificado y llave no arranca.

  python -m app.serve --cert cert.pem --key key.pem --db /var/lib/axis-enrollment/broker.db \
      --secrets /etc/axis-enrollment/secrets.json --admin-token-file /etc/axis-enrollment/admin.token
"""
from __future__ import annotations

import argparse
import hashlib
import logging
import sys
from pathlib import Path

import uvicorn

from .core import Broker, Settings
from .credentials import SecretFileSource
from .main import create_app


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cert", required=True)
    ap.add_argument("--key", required=True)
    ap.add_argument("--db", required=True)
    ap.add_argument("--secrets", required=True)
    ap.add_argument("--admin-token-file", required=True)
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8443)
    args = ap.parse_args(argv)
    for f in (args.cert, args.key, args.admin_token_file):
        if not Path(f).is_file():
            print(f"ERROR: falta {f}", file=sys.stderr)
            return 2
    admin_sha = hashlib.sha256(Path(args.admin_token_file).read_text().strip().encode()).hexdigest()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(message)s")
    broker = Broker(Settings(db_path=args.db), SecretFileSource(Path(args.secrets)))
    # access_log=False: la ruta lleva enrollment_id (público), pero se evita registrar más de lo necesario.
    uvicorn.run(create_app(broker, admin_sha), host=args.host, port=args.port,
                ssl_certfile=args.cert, ssl_keyfile=args.key, access_log=False, server_header=False)
    return 0


if __name__ == "__main__":
    sys.exit(main())
