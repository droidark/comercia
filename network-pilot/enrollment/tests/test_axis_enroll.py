"""Pruebas del cliente de enrolamiento (sin red ni broker real)."""
import base64
import hashlib
import hmac
import json
import os
import stat
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "client"))
import axis_enroll as ae  # noqa: E402

PHRASE = "alba brisa cobre duna eco faro"
PARAMS = {"time_cost": 3, "memory_kib": 65536, "parallelism": 4}


def test_normaliza_nfkc_minusculas_y_espacios():
    assert ae.normalize_phrase("  ALBA\tbrisa  Cobre\nduna eco ＦＡＲＯ ") == PHRASE


@pytest.mark.parametrize("raw", ["alba brisa cobre duna eco", "alba brisa cobre duna eco faro gris",
                                 "alba brisa cobre duna eco faró", "alba brisa c0bre duna eco faro"])
def test_rechaza_frases_invalidas(raw):
    with pytest.raises(ae.EnrollError):
        ae.normalize_phrase(raw)


def test_cadena_canonica_y_sha256_del_contrato():
    assert ae.canonical_string(PHRASE) == "axis-comercia-enrollment/v1|" + PHRASE
    expected = hashlib.sha256(("axis-comercia-enrollment/v1|" + PHRASE).encode()).hexdigest()
    assert ae.phrase_sha256(PHRASE) == expected


def test_prueba_hmac_es_reproducible_y_ligada_al_reto():
    salt, nonce = b"s" * 16, b"n" * 32
    key = ae.derive_key(PHRASE, salt, PARAMS)
    assert len(key) == 32 and key == ae.derive_key(PHRASE, salt, PARAMS)
    p = ae.proof(key, "enr-ejemplo-0001", nonce)
    msg = b"axis-comercia-enrollment/v1|proof|enr-ejemplo-0001|" + nonce
    assert p == hmac.new(key, msg, hashlib.sha256).hexdigest()
    assert p != ae.proof(key, "enr-ejemplo-0001", b"m" * 32)
    assert PHRASE not in p and ae.phrase_sha256(PHRASE) != p


@pytest.mark.parametrize("params", [{"time_cost": 1, "memory_kib": 65536, "parallelism": 4},
                                    {"time_cost": 3, "memory_kib": 1024, "parallelism": 4},
                                    {"time_cost": 3, "memory_kib": 65536, "parallelism": True},
                                    {}])
def test_rechaza_parametros_argon2_debiles(params):
    with pytest.raises(ae.EnrollError):
        ae.derive_key(PHRASE, b"s" * 16, params)


def test_rechaza_salt_corto():
    with pytest.raises(ae.EnrollError):
        ae.derive_key(PHRASE, b"s" * 8, PARAMS)


@pytest.mark.parametrize("url", ["http://broker.example", "https://", "https://u:p@broker.example",
                                 "https://broker.example/?x=1", "ftp://broker.example"])
def test_solo_https_limpio(url):
    with pytest.raises(ae.EnrollError):
        ae.check_broker_url(url)


def test_mdm_con_y_sin_credenciales(tmp_path):
    creds = {"auth_client_id": "id<&>", "auth_client_secret": "secreto-de-prueba"}
    xml = ae.render_mdm("lingering-moon-097c", 1, creds)
    root = ET.fromstring(xml)
    items = dict(zip([k.text for k in root.findall("key")], list(root)[1::2]))
    assert items["organization"].text == "lingering-moon-097c"
    assert items["service_mode"].text == "warp"
    assert items["auto_connect"].tag == "integer" and items["auto_connect"].text == "1"
    assert items["onboarding"].tag == "false"
    assert items["auth_client_id"].text == "id<&>"
    stripped = ae.render_mdm("lingering-moon-097c", 1, None)
    assert "auth_client" not in stripped and "secreto" not in stripped


def test_escritura_protegida_0600(tmp_path):
    target = tmp_path / "mdm.xml"
    ae.write_protected(str(target), "x")
    assert target.read_text() == "x"
    if os.name == "posix":
        assert stat.S_IMODE(target.stat().st_mode) == 0o600
    assert [p.name for p in tmp_path.iterdir()] == ["mdm.xml"]


def test_redeem_no_envia_la_frase_ni_su_hash(monkeypatch):
    sent = []

    def fake_post(url, body, timeout):
        sent.append((url, json.dumps(body)))
        if url.endswith("/challenge"):
            return {"challenge_id": "c1", "salt": base64.b64encode(b"s" * 16).decode(),
                    "nonce": base64.b64encode(b"n" * 32).decode(), "argon2id": PARAMS}
        return {"auth_client_id": "cid", "auth_client_secret": "csecret"}

    monkeypatch.setattr(ae, "_post", fake_post)
    creds = ae.redeem("https://broker.example", "enr-ejemplo-0001", PHRASE, 5)
    assert creds == {"auth_client_id": "cid", "auth_client_secret": "csecret"}
    assert [u for u, _ in sent] == ["https://broker.example/v1/enrollments/enr-ejemplo-0001/challenge",
                                    "https://broker.example/v1/enrollments/enr-ejemplo-0001/redeem"]
    blob = " ".join(b for _, b in sent)
    for word in PHRASE.split():
        assert word not in blob
    assert ae.phrase_sha256(PHRASE) not in blob


def test_enroll_exige_terminal(monkeypatch, tmp_path, capsys):
    monkeypatch.setattr(sys.stdin, "isatty", lambda: False)
    rc = ae.main(["enroll", "--mdm-path", str(tmp_path / "m.xml"), "--team", "lingering-moon-097c",
                  "--enrollment-id", "enr-ejemplo-0001", "--broker-url", "https://broker.example"])
    assert rc == ae.EXIT_USAGE and not (tmp_path / "m.xml").exists()


def test_strip_deja_mdm_sin_credenciales(tmp_path):
    target = tmp_path / "mdm.xml"
    target.write_text(ae.render_mdm("lingering-moon-097c", 1, {"auth_client_id": "a", "auth_client_secret": "b"}))
    assert ae.main(["strip-credentials", "--mdm-path", str(target), "--team", "lingering-moon-097c"]) == 0
    assert "auth_client" not in target.read_text()
