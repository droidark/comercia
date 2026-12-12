"""Núcleo del broker Axis Enrollment (contrato v1).

Estados de una solicitud: CREATED → CHALLENGED → CONSUMED | EXPIRED | REVOKED.

- Las seis palabras se generan con `secrets` (CSPRNG) desde una lista
  versionada y fijada por SHA-256; se devuelven una sola vez y nunca se guardan.
- Se guarda solo el material derivado con Argon2id (llave de 32 bytes) y su
  salt; se borra al consumir, expirar o revocar.
- Cada reto tiene nonce propio, caduca pronto y se marca usado al primer
  intento de redeem: un replay se rechaza.
- `redeem` corre en una transacción `BEGIN IMMEDIATE`: dos redeem concurrentes
  no pueden consumir la misma solicitud.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import logging
import secrets
import sqlite3
import threading
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Protocol

from argon2.low_level import Type, hash_secret_raw

SCHEME = "axis-comercia-enrollment/v1"
# v2 (decisión del usuario, 0025): seis valores elegidos por el usuario e
# importados localmente por el admin; NFKC sin minúsculas.
SCHEME_V2 = "axis-comercia-enrollment/v2"
SCHEMES = (SCHEME, SCHEME_V2)
WORDLIST_ID = "eff-short-1-v1"
WORDLIST_PATH = Path(__file__).resolve().parents[1] / "wordlists" / f"{WORDLIST_ID}.txt"
WORDLIST_SHA256 = "baa6dcee905fb968891ff3e7b55143ed048fac42c144ddf2a2de601f51568cf1"

# Piso del cliente (#16): t=3, m=64 MiB, p=1. El broker no puede proponer menos.
ARGON2_FLOOR = {"time_cost": 3, "memory_kib": 64 * 1024, "parallelism": 1}

CREATED, CHALLENGED, CONSUMED, EXPIRED, REVOKED = "CREATED", "CHALLENGED", "CONSUMED", "EXPIRED", "REVOKED"
TERMINAL = {CONSUMED, EXPIRED, REVOKED}

log = logging.getLogger("axis.enrollment")


class BrokerError(Exception):
    """Error con código HTTP y razón pública (sin secretos)."""

    def __init__(self, status: int, reason: str) -> None:
        super().__init__(reason)
        self.status = status
        self.reason = reason


class Blocked(BrokerError):
    """Falta una dependencia externa (Cloudflare, secret store, política)."""

    def __init__(self, reason: str) -> None:
        super().__init__(503, f"BLOCKED: {reason}")


@dataclass(frozen=True)
class Settings:
    db_path: str = ":memory:"
    enrollment_ttl_s: int = 600
    challenge_ttl_s: int = 60
    max_attempts: int = 3
    argon2: dict = field(default_factory=lambda: dict(time_cost=3, memory_kib=64 * 1024, parallelism=4))

    def __post_init__(self) -> None:
        for key, floor in ARGON2_FLOOR.items():
            value = self.argon2.get(key)
            if not isinstance(value, int) or isinstance(value, bool) or value < floor:
                raise ValueError(f"Argon2id débil: {key}={value!r} (mínimo {floor})")
        if self.max_attempts < 1 or self.enrollment_ttl_s < 1 or self.challenge_ttl_s < 1:
            raise ValueError("límites inválidos")


# --- palabras ----------------------------------------------------------------

def load_wordlist(path: Path = WORDLIST_PATH, expected_sha256: str = WORDLIST_SHA256) -> list[str]:
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected_sha256:
        raise RuntimeError("la lista de palabras no coincide con su SHA-256 fijado")
    words = parse_wordlist(raw.decode("utf-8"))
    if len(words) != len(set(words)) or not all(w.isalpha() and w.islower() and w.isascii() for w in words):
        raise RuntimeError("lista de palabras inválida")
    return words


def parse_wordlist(text: str) -> list[str]:
    """Una palabra por línea, o `número:palabra` / `número=palabra` (formato .env numerado).

    Con números, deben ser únicos y la lista se ordena por número; comentarios con `#`.
    """
    entries = []
    for line in text.splitlines():
        line = line.split("#", 1)[0].strip()
        if not line:
            continue
        for sep in (":", "="):
            if sep in line:
                number, word = (part.strip() for part in line.split(sep, 1))
                if not number.isdigit():
                    raise RuntimeError("lista numerada inválida")
                entries.append((int(number), word.lower()))
                break
        else:
            entries.append((len(entries), line.lower()))
    numbers = [n for n, _ in entries]
    if len(numbers) != len(set(numbers)):
        raise RuntimeError("números repetidos en la lista de palabras")
    return [word for _, word in sorted(entries)]


def generate_phrase(words: list[str]) -> str:
    return " ".join(secrets.choice(words) for _ in range(6))


def canonical(phrase: str, scheme: str = SCHEME) -> bytes:
    return f"{scheme}|{phrase}".encode("utf-8")


def derive(phrase: str, salt: bytes, p: dict, scheme: str = SCHEME) -> bytes:
    return hash_secret_raw(secret=canonical(phrase, scheme), salt=salt, time_cost=p["time_cost"],
                           memory_cost=p["memory_kib"], parallelism=p["parallelism"],
                           hash_len=32, type=Type.ID)


def expected_proof(key: bytes, enrollment_id: str, nonce: bytes, scheme: str = SCHEME) -> str:
    message = f"{scheme}|proof|{enrollment_id}|".encode("utf-8") + nonce
    return hmac.new(key, message, hashlib.sha256).hexdigest()


# --- credenciales --------------------------------------------------------------

class CredentialSource(Protocol):
    def credentials_for(self, token_ref: str) -> dict:
        """Devuelve {auth_client_id, auth_client_secret} del token concreto, o lanza Blocked."""


# --- almacenamiento -------------------------------------------------------------

SCHEMA = """
CREATE TABLE IF NOT EXISTS enrollments (
  id TEXT PRIMARY KEY, node_alias TEXT NOT NULL, role TEXT NOT NULL, token_ref TEXT NOT NULL,
  state TEXT NOT NULL, scheme TEXT NOT NULL, salt BLOB, key BLOB, argon2 TEXT NOT NULL,
  attempts INTEGER NOT NULL DEFAULT 0, created_at REAL NOT NULL, expires_at REAL NOT NULL,
  closed_at REAL, close_reason TEXT
);
CREATE TABLE IF NOT EXISTS challenges (
  id TEXT PRIMARY KEY, enrollment_id TEXT NOT NULL REFERENCES enrollments(id),
  nonce BLOB NOT NULL, expires_at REAL NOT NULL, used INTEGER NOT NULL DEFAULT 0
);
"""


class Broker:
    def __init__(self, settings: Settings, credentials: CredentialSource,
                 clock: Callable[[], float] = time.time, words: list[str] | None = None) -> None:
        self.settings = settings
        self.credentials = credentials
        self.clock = clock
        self.words = words or load_wordlist()
        self._lock = threading.Lock()
        self.db = sqlite3.connect(settings.db_path, check_same_thread=False, isolation_level=None, timeout=10)
        self.db.execute("PRAGMA foreign_keys = ON")
        if settings.db_path != ":memory:":
            self.db.execute("PRAGMA journal_mode = WAL")
        self.db.executescript(SCHEMA)

    # Una transacción de escritura a la vez (BEGIN IMMEDIATE); el lock cubre
    # además los hilos que comparten esta conexión.
    def _tx(self):
        broker = self

        class _Tx:
            def __enter__(self_inner):
                broker._lock.acquire()
                broker.db.execute("BEGIN IMMEDIATE")
                return broker.db

            def __exit__(self_inner, exc_type, exc, tb):
                try:
                    broker.db.execute("ROLLBACK" if exc_type else "COMMIT")
                finally:
                    broker._lock.release()
                return False

        return _Tx()

    def _close(self, db, enrollment_id: str, state: str, reason: str) -> None:
        db.execute("UPDATE enrollments SET state=?, key=NULL, salt=NULL, closed_at=?, close_reason=? WHERE id=?",
                   (state, self.clock(), reason, enrollment_id))
        log.info("enrollment %s -> %s (%s)", enrollment_id, state, reason)

    # -- administración --
    def create(self, node_alias: str, role: str, token_ref: str, imported_phrase: str | None = None) -> dict:
        """v1: genera las palabras (se devuelven una vez). v2: `imported_phrase` ya
        normalizada por el admin en local; no se devuelve."""
        enrollment_id = "enr-" + secrets.token_hex(8)
        scheme = SCHEME_V2 if imported_phrase is not None else SCHEME
        phrase = imported_phrase if imported_phrase is not None else generate_phrase(self.words)
        salt = secrets.token_bytes(16)
        params = self.settings.argon2
        key = derive(phrase, salt, params, scheme)
        now = self.clock()
        with self._tx() as db:
            db.execute("INSERT INTO enrollments (id,node_alias,role,token_ref,state,scheme,salt,key,argon2,"
                       "created_at,expires_at) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                       (enrollment_id, node_alias, role, token_ref, CREATED, scheme, salt, key,
                        json.dumps(params, sort_keys=True), now, now + self.settings.enrollment_ttl_s))
        log.info("enrollment %s created for %s/%s (%s)", enrollment_id, node_alias, role, scheme)
        out = {"enrollment_id": enrollment_id, "scheme": scheme, "expires_at": now + self.settings.enrollment_ttl_s}
        if imported_phrase is None:
            out.update(words=phrase, wordlist=WORDLIST_ID)
        return out

    def revoke(self, enrollment_id: str, reason: str = "admin") -> dict:
        with self._tx() as db:
            row = db.execute("SELECT state FROM enrollments WHERE id=?", (enrollment_id,)).fetchone()
            if row is None:
                raise BrokerError(404, "enrollment desconocido")
            if row[0] not in TERMINAL:
                self._close(db, enrollment_id, REVOKED, reason)
        return self.status(enrollment_id)

    def status(self, enrollment_id: str) -> dict:
        row = self.db.execute("SELECT id,node_alias,role,state,attempts,expires_at,close_reason FROM enrollments"
                              " WHERE id=?", (enrollment_id,)).fetchone()
        if row is None:
            raise BrokerError(404, "enrollment desconocido")
        keys = ("enrollment_id", "node_alias", "role", "state", "attempts", "expires_at", "close_reason")
        return dict(zip(keys, row))

    # -- nodo --
    def _live(self, db, enrollment_id: str):
        row = db.execute("SELECT state, expires_at, attempts, salt, key, argon2, scheme FROM enrollments WHERE id=?",
                         (enrollment_id,)).fetchone()
        if row is None:
            raise BrokerError(404, "enrollment desconocido")
        state, expires_at, attempts, salt, key, params, scheme = row
        if state in TERMINAL:
            raise BrokerError(410, f"enrollment {state}")
        if self.clock() >= expires_at:
            self._close(db, enrollment_id, EXPIRED, "ttl")
            return None
        return state, attempts, salt, key, params, scheme

    def challenge(self, enrollment_id: str, scheme: str) -> dict:
        if scheme not in SCHEMES:
            raise BrokerError(400, "esquema no soportado")
        with self._tx() as db:
            live = self._live(db, enrollment_id)
            if live is None:
                expired = True
            else:
                expired = False
                _, _, salt, _, params, stored_scheme = live
                if scheme != stored_scheme:
                    raise BrokerError(400, "el esquema no coincide con la solicitud")
                challenge_id = "chl-" + secrets.token_hex(12)
                nonce = secrets.token_bytes(32)
                db.execute("INSERT INTO challenges (id,enrollment_id,nonce,expires_at) VALUES (?,?,?,?)",
                           (challenge_id, enrollment_id, nonce, self.clock() + self.settings.challenge_ttl_s))
                db.execute("UPDATE enrollments SET state=? WHERE id=?", (CHALLENGED, enrollment_id))
        if expired:
            raise BrokerError(410, "enrollment EXPIRED")
        return {"challenge_id": challenge_id, "scheme": scheme, "salt": base64.b64encode(salt).decode(),
                "nonce": base64.b64encode(nonce).decode(), "argon2id": json.loads(params)}

    def redeem(self, enrollment_id: str, challenge_id: object, proof: object) -> dict:
        if not isinstance(challenge_id, str) or not isinstance(proof, str):
            raise BrokerError(400, "faltan challenge_id o proof")
        outcome: BrokerError | dict
        with self._tx() as db:
            outcome = self._redeem_locked(db, enrollment_id, challenge_id, proof)
            # Un error de credenciales (Blocked) revierte la transacción: la solicitud no se consume.
            if isinstance(outcome, Blocked):
                raise outcome
        if isinstance(outcome, BrokerError):
            raise outcome
        return outcome

    def _redeem_locked(self, db, enrollment_id: str, challenge_id: str, proof: str):
        live = self._live(db, enrollment_id)
        if live is None:
            return BrokerError(410, "enrollment EXPIRED")
        state, attempts, salt, key, _, scheme = live
        ch = db.execute("SELECT nonce, expires_at, used FROM challenges WHERE id=? AND enrollment_id=?",
                        (challenge_id, enrollment_id)).fetchone()
        if ch is None or state != CHALLENGED:
            return BrokerError(400, "reto desconocido")
        nonce, ch_expires, used = ch
        db.execute("UPDATE challenges SET used=1 WHERE id=?", (challenge_id,))
        if used:
            return self._fail(db, enrollment_id, attempts, 409, "reto ya usado (replay)")
        if self.clock() >= ch_expires:
            return self._fail(db, enrollment_id, attempts, 410, "reto caducado")
        if not hmac.compare_digest(expected_proof(key, enrollment_id, nonce, scheme), proof):
            return self._fail(db, enrollment_id, attempts, 403, "prueba inválida")
        token_ref = db.execute("SELECT token_ref FROM enrollments WHERE id=?", (enrollment_id,)).fetchone()[0]
        try:
            creds = self.credentials.credentials_for(token_ref)
        except Blocked as exc:
            log.warning("enrollment %s blocked: %s", enrollment_id, exc.reason)
            return exc
        self._close(db, enrollment_id, CONSUMED, "redeemed")
        return {"auth_client_id": creds["auth_client_id"], "auth_client_secret": creds["auth_client_secret"]}

    def _fail(self, db, enrollment_id: str, attempts: int, status: int, reason: str) -> BrokerError:
        attempts += 1
        db.execute("UPDATE enrollments SET attempts=? WHERE id=?", (attempts, enrollment_id))
        log.info("enrollment %s attempt %d failed: %s", enrollment_id, attempts, reason)
        if attempts >= self.settings.max_attempts:
            self._close(db, enrollment_id, REVOKED, "max-attempts")
        return BrokerError(status, reason)
