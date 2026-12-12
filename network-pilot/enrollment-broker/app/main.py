"""API HTTP del broker Axis Enrollment (FastAPI).

Públicas para el nodo:
  GET  /health
  POST /v1/enrollments/{id}/challenge   {"scheme": "axis-comercia-enrollment/v1"}
  POST /v1/enrollments/{id}/redeem      {"challenge_id", "proof"}
Administración (Bearer con el token de BROKER_ADMIN_TOKEN_FILE):
  POST /v1/admin/enrollments            {"node_alias", "role", "token_ref"} → palabras, una sola vez
  POST /v1/admin/enrollments/{id}/revoke
  GET  /v1/admin/enrollments/{id}

Nunca escribe en logs palabras, Client ID, Client Secret ni tokens.
"""
from __future__ import annotations

import hashlib
import hmac
import re

from fastapi import Depends, FastAPI, Header, HTTPException, Request
from fastapi.responses import JSONResponse

from . import core

ID_RE = re.compile(r"^enr-[0-9a-f]{16}$")
ALIAS_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,62}$")


def create_app(broker: core.Broker, admin_token_sha256: str | None) -> FastAPI:
    app = FastAPI(title="Axis Enrollment", version="1", docs_url=None, redoc_url=None, openapi_url=None)

    @app.exception_handler(core.BrokerError)
    async def _broker_error(_: Request, exc: core.BrokerError):
        return JSONResponse(status_code=exc.status, content={"error": exc.reason},
                            headers={"Cache-Control": "no-store"})

    @app.middleware("http")
    async def _no_store(request: Request, call_next):
        response = await call_next(request)
        response.headers["Cache-Control"] = "no-store"
        return response

    def admin(authorization: str = Header(default="")) -> None:
        if not admin_token_sha256:
            raise HTTPException(503, "BLOCKED: sin token de administración configurado")
        given = authorization.removeprefix("Bearer ").encode("utf-8")
        if not hmac.compare_digest(hashlib.sha256(given).hexdigest(), admin_token_sha256):
            raise HTTPException(401, "no autorizado")

    def check_id(enrollment_id: str) -> str:
        if not ID_RE.match(enrollment_id):
            raise core.BrokerError(404, "enrollment desconocido")
        return enrollment_id

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok", "service": "axis-enrollment", "contract": core.SCHEME,
                "wordlist": core.WORDLIST_ID}

    @app.post("/v1/enrollments/{enrollment_id}/challenge")
    def challenge(enrollment_id: str, body: dict) -> dict:
        return broker.challenge(check_id(enrollment_id), body.get("scheme"))

    @app.post("/v1/enrollments/{enrollment_id}/redeem")
    def redeem(enrollment_id: str, body: dict) -> dict:
        return broker.redeem(check_id(enrollment_id), body.get("challenge_id"), body.get("proof"))

    @app.post("/v1/admin/enrollments", dependencies=[Depends(admin)])
    def create(body: dict) -> dict:
        alias, role, token_ref = body.get("node_alias"), body.get("role"), body.get("token_ref")
        if not all(isinstance(v, str) and ALIAS_RE.match(v) for v in (alias, role, token_ref)):
            raise core.BrokerError(400, "node_alias, role y token_ref deben ser alias válidos")
        return broker.create(alias, role, token_ref)

    @app.post("/v1/admin/enrollments/{enrollment_id}/revoke", dependencies=[Depends(admin)])
    def revoke(enrollment_id: str) -> dict:
        return broker.revoke(check_id(enrollment_id))

    @app.get("/v1/admin/enrollments/{enrollment_id}", dependencies=[Depends(admin)])
    def status(enrollment_id: str) -> dict:
        return broker.status(check_id(enrollment_id))

    return app
