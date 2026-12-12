"""Pruebas del broker Axis Enrollment, con el cliente real de #16 y Cloudflare simulado."""
from __future__ import annotations

import hashlib
import http.server
import json
import logging
import sys
import threading
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT.parent / "enrollment" / "client"))

import axis_enroll as client  # noqa: E402  cliente del PR #16
from app import core  # noqa: E402
from app.credentials import SecretFileSource, SimulatedCloudflare  # noqa: E402
from app.main import create_app  # noqa: E402

ADMIN = "token-admin-de-prueba"
CID, CSECRET = "cid-simulado.access", "csecret-simulado-0123456789abcdef"
POLICY = {"decision": "non_identity", "include": [{"service_token": "tok-node-b"}]}


class Clock:
    def __init__(self) -> None:
        self.t = 1_000_000.0

    def __call__(self) -> float:
        return self.t


@pytest.fixture
def env():
    clock = Clock()
    cf = SimulatedCloudflare(tokens={"tok-node-b": {"auth_client_id": CID, "auth_client_secret": CSECRET}},
                             policies={"tok-node-b": POLICY})
    broker = core.Broker(core.Settings(), cf, clock=clock)
    api = TestClient(create_app(broker, hashlib.sha256(ADMIN.encode()).hexdigest()))
    return broker, api, clock, cf


def create(api) -> dict:
    r = api.post("/v1/admin/enrollments", json={"node_alias": "comercia-node-b", "role": "comercia-worker",
                                                 "token_ref": "tok-node-b"},
                 headers={"Authorization": f"Bearer {ADMIN}"})
    assert r.status_code == 200, r.text
    return r.json()


def proof_for(api, eid: str, words: str) -> tuple[str, str]:
    ch = api.post(f"/v1/enrollments/{eid}/challenge", json={"scheme": core.SCHEME}).json()
    import base64
    key = client.derive_key(client.normalize_phrase(words), base64.b64decode(ch["salt"]), ch["argon2id"])
    return ch["challenge_id"], client.proof(key, eid, base64.b64decode(ch["nonce"]))


def state(broker, eid):
    return broker.status(eid)["state"]


# --- palabras y contrato ----------------------------------------------------

def test_lista_fijada_y_frase_csprng(env):
    broker, api, *_ = env
    words = core.load_wordlist()
    assert len(words) == 1295 and "yo-yo" not in words
    a, b = create(api), create(api)
    for item in (a, b):
        parts = item["words"].split()
        assert len(parts) == 6 and all(w in words for w in parts)
        assert client.ENROLLMENT_ID_RE.match(item["enrollment_id"])
    assert a["words"] != b["words"] and a["wordlist"] == core.WORDLIST_ID


def test_lista_alterada_se_rechaza(tmp_path):
    bad = tmp_path / "w.txt"
    bad.write_bytes(core.WORDLIST_PATH.read_bytes() + b"extra\n")
    with pytest.raises(RuntimeError):
        core.load_wordlist(bad)


def test_contrato_canonico_reproducible():
    raw = (ROOT / "contracts/enrollment-broker-v1.json").read_bytes().rstrip(b"\n")
    canon = json.dumps(json.loads(raw), sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    assert raw == canon
    assert hashlib.sha256(canon).hexdigest() == (ROOT / "contracts/enrollment-broker-v1.sha256").read_text().strip()
    c = json.loads(raw)
    assert c["wordlist"]["sha256"] == core.WORDLIST_SHA256 and c["limits"]["max_attempts"] == 3


# --- flujo completo con el cliente de #16 ---------------------------------------

def test_flujo_completo_con_el_cliente_real(env, monkeypatch):
    broker, api, *_ = env
    item = create(api)

    def post(url, body, timeout):
        r = api.post(url.removeprefix("https://broker.test"), json=body)
        if r.status_code != 200:
            raise client.EnrollError(f"HTTP {r.status_code}", client.EXIT_BROKER)
        return r.json()

    monkeypatch.setattr(client, "_post", post)
    # El cliente normaliza: mayúsculas y espacios de más no cambian la prueba.
    phrase = client.normalize_phrase("  " + item["words"].upper().replace(" ", "   ") + " ")
    creds = client.redeem("https://broker.test", item["enrollment_id"], phrase, 5)
    assert creds == {"auth_client_id": CID, "auth_client_secret": CSECRET}
    assert state(broker, item["enrollment_id"]) == core.CONSUMED


def test_no_se_guarda_la_frase_y_la_llave_se_borra(env):
    broker, api, *_ = env
    item = create(api)
    dump = "\n".join(broker.db.iterdump())
    assert item["words"] not in dump
    assert hashlib.sha256(core.canonical(item["words"])).hexdigest() not in dump
    cid, p = proof_for(api, item["enrollment_id"], item["words"])
    assert api.post(f"/v1/enrollments/{item['enrollment_id']}/redeem", json={"challenge_id": cid, "proof": p}).status_code == 200
    row = broker.db.execute("SELECT key, salt FROM enrollments WHERE id=?", (item["enrollment_id"],)).fetchone()
    assert row == (None, None)


# --- expiración, intentos, replay, revocación, consumo único ----------------------

def test_expiracion_de_la_solicitud(env):
    broker, api, clock, _ = env
    item = create(api)
    clock.t += 601
    r = api.post(f"/v1/enrollments/{item['enrollment_id']}/challenge", json={"scheme": core.SCHEME})
    assert r.status_code == 410 and state(broker, item["enrollment_id"]) == core.EXPIRED


def test_reto_caducado_cuenta_intento(env):
    broker, api, clock, _ = env
    item = create(api)
    cid, p = proof_for(api, item["enrollment_id"], item["words"])
    clock.t += 61
    r = api.post(f"/v1/enrollments/{item['enrollment_id']}/redeem", json={"challenge_id": cid, "proof": p})
    assert r.status_code == 410 and broker.status(item["enrollment_id"])["attempts"] == 1


def test_tres_intentos_fallidos_revocan(env):
    broker, api, *_ = env
    item = create(api)
    eid = item["enrollment_id"]
    for i in range(3):
        cid, _ = proof_for(api, eid, item["words"])
        r = api.post(f"/v1/enrollments/{eid}/redeem", json={"challenge_id": cid, "proof": "0" * 64})
        assert r.status_code == 403
    assert state(broker, eid) == core.REVOKED and broker.status(eid)["close_reason"] == "max-attempts"
    assert api.post(f"/v1/enrollments/{eid}/challenge", json={"scheme": core.SCHEME}).status_code == 410


def test_replay_del_mismo_reto(env):
    broker, api, *_ = env
    item = create(api)
    eid = item["enrollment_id"]
    cid, p = proof_for(api, eid, item["words"])
    assert api.post(f"/v1/enrollments/{eid}/redeem", json={"challenge_id": cid, "proof": "f" * 64}).status_code == 403
    assert api.post(f"/v1/enrollments/{eid}/redeem", json={"challenge_id": cid, "proof": p}).status_code == 409
    assert broker.status(eid)["attempts"] == 2 and state(broker, eid) == core.CHALLENGED


def test_revocacion(env):
    broker, api, *_ = env
    item = create(api)
    eid = item["enrollment_id"]
    cid, p = proof_for(api, eid, item["words"])
    r = api.post(f"/v1/admin/enrollments/{eid}/revoke", headers={"Authorization": f"Bearer {ADMIN}"})
    assert r.status_code == 200 and r.json()["state"] == core.REVOKED
    assert api.post(f"/v1/enrollments/{eid}/redeem", json={"challenge_id": cid, "proof": p}).status_code == 410


def test_consumo_unico(env):
    broker, api, *_ = env
    item = create(api)
    eid = item["enrollment_id"]
    c1, p1 = proof_for(api, eid, item["words"])
    c2, p2 = proof_for(api, eid, item["words"])
    assert api.post(f"/v1/enrollments/{eid}/redeem", json={"challenge_id": c1, "proof": p1}).status_code == 200
    assert api.post(f"/v1/enrollments/{eid}/redeem", json={"challenge_id": c2, "proof": p2}).status_code == 410


@pytest.mark.parametrize("same_challenge", [False, True])
def test_doble_redeem_concurrente(env, same_challenge):
    broker, api, *_ = env
    item = create(api)
    eid = item["enrollment_id"]
    pairs = [proof_for(api, eid, item["words"])]
    pairs.append(pairs[0] if same_challenge else proof_for(api, eid, item["words"]))
    barrier, results = threading.Barrier(2), []

    def go(cid, p):
        barrier.wait()
        try:
            results.append(broker.redeem(eid, cid, p))
        except core.BrokerError as exc:
            results.append(exc.status)

    threads = [threading.Thread(target=go, args=pair) for pair in pairs]
    [t.start() for t in threads]
    [t.join() for t in threads]
    winners = [r for r in results if isinstance(r, dict)]
    assert len(winners) == 1 and len(results) == 2
    assert state(broker, eid) == core.CONSUMED


# --- Cloudflare / política -----------------------------------------------------------

@pytest.mark.parametrize("mutate", [
    lambda cf: cf.tokens.clear(),
    lambda cf: cf.policies.clear(),
    lambda cf: cf.policies.__setitem__("tok-node-b", {"decision": "non_identity", "include": [{"any_valid_service_token": {}}]}),
    lambda cf: cf.policies.__setitem__("tok-node-b", {"decision": "allow", "include": [{"service_token": "tok-node-b"}]}),
    lambda cf: cf.policies.__setitem__("tok-node-b", {"decision": "non_identity", "include": [{"service_token": "tok-node-b"}, {"service_token": "otro"}]}),
])
def test_sin_token_o_politica_concreta_es_blocked_y_no_consume(env, mutate):
    broker, api, _, cf = env
    item = create(api)
    eid = item["enrollment_id"]
    mutate(cf)
    cid, p = proof_for(api, eid, item["words"])
    r = api.post(f"/v1/enrollments/{eid}/redeem", json={"challenge_id": cid, "proof": p})
    assert r.status_code == 503 and r.json()["error"].startswith("BLOCKED")
    assert state(broker, eid) == core.CHALLENGED and broker.status(eid)["attempts"] == 0


def test_secret_store_exige_0600(tmp_path):
    store = tmp_path / "secrets.json"
    store.write_text(json.dumps({"tok-node-b": {"auth_client_id": CID, "auth_client_secret": CSECRET, "policy": POLICY}}))
    store.chmod(0o644)
    with pytest.raises(core.Blocked):
        SecretFileSource(store).credentials_for("tok-node-b")
    store.chmod(0o600)
    assert SecretFileSource(store).credentials_for("tok-node-b")["auth_client_id"] == CID
    with pytest.raises(core.Blocked):
        SecretFileSource(tmp_path / "no-existe.json").credentials_for("tok-node-b")


# --- seguridad --------------------------------------------------------------------------

@pytest.mark.parametrize("params", [dict(time_cost=2, memory_kib=65536, parallelism=4),
                                    dict(time_cost=3, memory_kib=32768, parallelism=4),
                                    dict(time_cost=3, memory_kib=65536, parallelism=0)])
def test_broker_no_arranca_con_argon2_debil(params):
    with pytest.raises(ValueError):
        core.Settings(argon2=params)


def test_cliente_rechaza_argon2_debil_del_broker():
    with pytest.raises(client.EnrollError):
        client.derive_key("a b c d e f", b"s" * 16, {"time_cost": 1, "memory_kib": 8, "parallelism": 1})


@pytest.mark.parametrize("url", ["http://broker.test", "https://u:p@broker.test", "https://broker.test/?x=1"])
def test_cliente_rechaza_url_invalida(url):
    with pytest.raises(client.EnrollError):
        client.check_broker_url(url)


def test_cliente_no_sigue_redirecciones():
    class Redirect(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            self.send_response(302)
            self.send_header("Location", "http://evil.test/steal")
            self.end_headers()

        def log_message(self, *a):
            pass

    server = http.server.HTTPServer(("127.0.0.1", 0), Redirect)
    threading.Thread(target=server.handle_request, daemon=True).start()
    with pytest.raises(client.EnrollError) as exc:
        client._post(f"http://127.0.0.1:{server.server_port}/x", {}, 5)
    assert "302" in str(exc.value)
    server.server_close()


def test_admin_requiere_token(env):
    broker, api, *_ = env
    assert api.post("/v1/admin/enrollments", json={}).status_code == 401
    assert api.post("/v1/admin/enrollments", json={}, headers={"Authorization": "Bearer otro"}).status_code == 401
    unconfigured = TestClient(create_app(broker, None))
    assert unconfigured.post("/v1/admin/enrollments", json={}).status_code == 503


def test_logs_y_respuestas_sin_secretos(env, caplog):
    broker, api, *_ = env
    caplog.set_level(logging.DEBUG)
    item = create(api)
    eid = item["enrollment_id"]
    cid, bad = proof_for(api, eid, item["words"])
    api.post(f"/v1/enrollments/{eid}/redeem", json={"challenge_id": cid, "proof": "0" * 64})
    cid, p = proof_for(api, eid, item["words"])
    api.post(f"/v1/enrollments/{eid}/redeem", json={"challenge_id": cid, "proof": p})
    status = api.get(f"/v1/admin/enrollments/{eid}", headers={"Authorization": f"Bearer {ADMIN}"}).text
    health = api.get("/health")
    text = caplog.text + status + health.text
    for secret in [*item["words"].split(), CID, CSECRET, ADMIN, p]:
        assert secret not in text, secret
    assert health.headers["cache-control"] == "no-store"


def test_lista_numerada_numero_palabra():
    assert core.parse_wordlist("# lista\n2:Brisa\n1: alba\n3=cobre\n") == ["alba", "brisa", "cobre"]
    with pytest.raises(RuntimeError):
        core.parse_wordlist("1:alba\n1:brisa\n")


# --- contrato v2: seis valores del usuario importados por el admin -----------------

V2_VALUES = ["Alfa#1x", "B3ta-Zeta!", "GAMMA_42", "d€lta.Q", "EPS!", "Zeta%9w"]


def v2_file(tmp_path, values=V2_VALUES, mode=0o600, crlf=True):
    f = tmp_path / ".env"
    nl = "\r\n" if crlf else "\n"
    f.write_text(nl.join(f"{i}:{v}" for i, v in enumerate(values, 1)) + nl, encoding="utf-8", newline="")
    f.chmod(mode)
    return f


def test_v2_admin_importa_y_el_nodo_redime_con_el_archivo(env, tmp_path, monkeypatch, capsys):
    broker, api, *_ = env
    f = v2_file(tmp_path)
    phrase = client.normalize_phrase_v2(client.read_numbered_file(str(f)))
    item = broker.create("comercia-node-b", "comercia-worker", "tok-node-b", imported_phrase=phrase)
    assert item["scheme"] == core.SCHEME_V2 and "words" not in item

    def post(url, body, timeout):
        r = api.post(url.removeprefix("https://broker.test"), json=body)
        if r.status_code != 200:
            raise client.EnrollError(f"HTTP {r.status_code}", client.EXIT_BROKER)
        return r.json()

    monkeypatch.setattr(client, "_post", post)
    rc = client.main(["enroll", "--mdm-path", str(tmp_path / "mdm.xml"), "--team", "lingering-moon-097c",
                      "--enrollment-id", item["enrollment_id"], "--broker-url", "https://broker.test",
                      "--phrase-file", str(f)])
    out = capsys.readouterr()
    assert rc == 0 and state(broker, item["enrollment_id"]) == core.CONSUMED
    assert CSECRET in (tmp_path / "mdm.xml").read_text()
    for v in V2_VALUES:
        assert v not in out.out + out.err


def test_v2_respeta_mayusculas_y_no_mezcla_esquemas(env, tmp_path):
    broker, api, *_ = env
    phrase = client.normalize_phrase_v2(V2_VALUES)
    item = broker.create("comercia-node-b", "comercia-worker", "tok-node-b", imported_phrase=phrase)
    eid = item["enrollment_id"]
    assert api.post(f"/v1/enrollments/{eid}/challenge", json={"scheme": core.SCHEME}).status_code == 400
    import base64
    ch = api.post(f"/v1/enrollments/{eid}/challenge", json={"scheme": core.SCHEME_V2}).json()
    lower = phrase.lower()
    key = client.derive_key(lower, base64.b64decode(ch["salt"]), ch["argon2id"], core.SCHEME_V2)
    bad = client.proof(key, eid, base64.b64decode(ch["nonce"]), core.SCHEME_V2)
    assert api.post(f"/v1/enrollments/{eid}/redeem", json={"challenge_id": ch["challenge_id"], "proof": bad}).status_code == 403


@pytest.mark.parametrize("content,why", [
    ("1:a\n2:b\n3:c\n4:d\n5:e\n", "faltan valores"),
    ("1:a\n1:b\n3:c\n4:d\n5:e\n6:f\n", "número repetido"),
    ("1:a\n2:b b\n3:c\n4:d\n5:e\n6:f\n", "espacio dentro"),
    ("a\nb\nc\nd\ne\nf\n", "sin número"),
])
def test_v2_archivo_invalido(tmp_path, content, why):
    f = tmp_path / ".env"
    f.write_text(content)
    f.chmod(0o600)
    with pytest.raises(client.EnrollError):
        client.normalize_phrase_v2(client.read_numbered_file(str(f)))


def test_v2_archivo_legible_por_otros_se_rechaza(tmp_path):
    with pytest.raises(client.EnrollError):
        client.read_numbered_file(str(v2_file(tmp_path, mode=0o644)))


def test_v2_herramienta_admin_no_imprime_valores(tmp_path, capsys):
    from app import admin
    db = tmp_path / "b.db"
    rc = admin.main(["import", "--db", str(db), "--phrase-file", str(v2_file(tmp_path)), "--alias", "comercia-node-b",
                     "--role", "comercia-worker", "--token-ref", "tok-node-b"])
    out = capsys.readouterr()
    assert rc == 0 and json.loads(out.out)["scheme"] == core.SCHEME_V2
    for v in V2_VALUES:
        assert v not in out.out + out.err
    import sqlite3
    dump = "\n".join(sqlite3.connect(db).iterdump())
    assert not any(v in dump for v in V2_VALUES)


def test_serve_no_arranca_sin_tls(tmp_path, capsys):
    from app import serve
    rc = serve.main(["--cert", str(tmp_path / "c.pem"), "--key", str(tmp_path / "k.pem"), "--db", str(tmp_path / "b.db"),
                     "--secrets", str(tmp_path / "s.json"), "--admin-token-file", str(tmp_path / "a.token")])
    assert rc == 2 and "falta" in capsys.readouterr().err
