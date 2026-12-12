"""Fuentes de credenciales del service token concreto de cada nodo.

- `SecretFileSource`: secret store local (archivo JSON solo legible por el
  dueño del proceso, 0600). Mapea `token_ref` → {auth_client_id, auth_client_secret}
  y la política Service Auth que lo autoriza. Es la vía real del piloto.
- `SimulatedCloudflare`: adaptador simulado para pruebas e integración. Modela
  tokens y políticas y rechaza las que usan "Any Access Service Token".

Las dos lanzan `Blocked` si falta el token, la política o la política no
está ligada a ese token concreto: nunca simulan éxito.
"""
from __future__ import annotations

import json
import os
import stat
from dataclasses import dataclass, field
from pathlib import Path

from .core import Blocked


def _check_policy(token_ref: str, policy: dict | None) -> None:
    if not policy:
        raise Blocked(f"sin política Service Auth para {token_ref}")
    if policy.get("decision") != "non_identity":
        raise Blocked("la política no es Service Auth (decision=non_identity)")
    include = policy.get("include") or []
    if any(rule.get("any_valid_service_token") for rule in include):
        raise Blocked("la política acepta cualquier service token; se exige uno concreto")
    if include != [{"service_token": token_ref}]:
        raise Blocked(f"la política no está ligada solo a {token_ref}")


@dataclass
class SimulatedCloudflare:
    tokens: dict = field(default_factory=dict)    # token_ref -> {auth_client_id, auth_client_secret}
    policies: dict = field(default_factory=dict)  # token_ref -> política

    def credentials_for(self, token_ref: str) -> dict:
        creds = self.tokens.get(token_ref)
        if not creds:
            raise Blocked(f"service token {token_ref} inexistente")
        _check_policy(token_ref, self.policies.get(token_ref))
        return dict(creds)


@dataclass
class SecretFileSource:
    path: Path

    def credentials_for(self, token_ref: str) -> dict:
        if not self.path.exists():
            raise Blocked("no existe el secret store")
        mode = self.path.stat().st_mode
        if os.name == "posix" and stat.S_IMODE(mode) & 0o077:
            raise Blocked("el secret store debe ser 0600")
        entry = json.loads(self.path.read_text(encoding="utf-8")).get(token_ref)
        if not entry or not entry.get("auth_client_id") or not entry.get("auth_client_secret"):
            raise Blocked(f"service token {token_ref} inexistente en el secret store")
        _check_policy(token_ref, entry.get("policy"))
        return {"auth_client_id": entry["auth_client_id"], "auth_client_secret": entry["auth_client_secret"]}
