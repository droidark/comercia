from __future__ import annotations

import hashlib
import json
import os
import re
import time
from dataclasses import dataclass
from datetime import datetime, timezone

import httpx
from fastapi import FastAPI, HTTPException


ALIAS_RE = re.compile(r"^[a-z0-9][a-z0-9._-]{0,62}$")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class Settings:
    node_id: str = "unconfigured"
    role: str = "unconfigured"
    peer_url: str | None = None
    service_version: str = "0.1.0"
    peer_timeout_seconds: float = 3.0

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            node_id=os.getenv("NODE_ID", "unconfigured").strip().lower(),
            role=os.getenv("NODE_ROLE", "unconfigured").strip().lower(),
            peer_url=os.getenv("PEER_URL", "").strip().rstrip("/") or None,
            service_version=os.getenv("SERVICE_VERSION", "0.1.0").strip(),
            peer_timeout_seconds=float(os.getenv("PEER_TIMEOUT_SECONDS", "3.0")),
        )

    @property
    def configured(self) -> bool:
        return bool(ALIAS_RE.fullmatch(self.node_id)) and bool(
            ALIAS_RE.fullmatch(self.role)
        ) and "unconfigured" not in {self.node_id, self.role}

    @property
    def identity_sha256(self) -> str:
        canonical = (
            f"axis.health/v1|{self.node_id}|{self.role}|{self.service_version}"
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def create_app(
    settings: Settings | None = None,
    peer_transport: httpx.AsyncBaseTransport | None = None,
) -> FastAPI:
    config = settings or Settings.from_env()
    started_at = utc_now()
    app = FastAPI(title="Axis-ComercIA Node Health", version=config.service_version)

    @app.get("/health")
    async def health() -> dict[str, object]:
        return {
            "schema": "axis.health/v1",
            "status": "UP",
            "node_id": config.node_id,
            "role": config.role,
            "service": "node-health",
            "version": config.service_version,
            "identity_sha256": config.identity_sha256,
            "started_at": started_at,
            "checked_at": utc_now(),
        }

    @app.get("/health/live")
    async def live() -> dict[str, str]:
        return {"status": "UP", "node_id": config.node_id}

    @app.get("/health/ready")
    async def ready() -> dict[str, str]:
        if not config.configured:
            raise HTTPException(status_code=503, detail="node identity is not configured")
        return {"status": "READY", "node_id": config.node_id, "role": config.role}

    @app.get("/peer/health")
    async def peer_health() -> dict[str, object]:
        if not config.peer_url:
            raise HTTPException(status_code=503, detail="peer is not configured")

        started = time.perf_counter()
        try:
            async with httpx.AsyncClient(
                transport=peer_transport,
                timeout=config.peer_timeout_seconds,
            ) as client:
                response = await client.get(f"{config.peer_url}/health")
                response.raise_for_status()
                peer = response.json()
        except (httpx.HTTPError, ValueError) as exc:
            raise HTTPException(status_code=502, detail="peer is unreachable") from exc

        required = {"schema", "status", "node_id", "role", "identity_sha256"}
        if not isinstance(peer, dict) or not required.issubset(peer):
            raise HTTPException(status_code=502, detail="peer returned an invalid contract")

        canonical = json.dumps(peer, sort_keys=True, separators=(",", ":"))
        return {
            "schema": "axis.peer-health/v1",
            "reachable": True,
            "source_node_id": config.node_id,
            "target_node_id": peer["node_id"],
            "target_role": peer["role"],
            "target_status": peer["status"],
            "latency_ms": round((time.perf_counter() - started) * 1000, 3),
            "payload_sha256": hashlib.sha256(canonical.encode("utf-8")).hexdigest(),
            "checked_at": utc_now(),
        }

    return app


app = create_app()
