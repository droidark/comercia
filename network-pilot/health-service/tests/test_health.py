import httpx
from fastapi.testclient import TestClient

from app.main import Settings, create_app


def test_health_identifies_node_and_role() -> None:
    settings = Settings(node_id="axis-node-a", role="axis-controller")
    client = TestClient(create_app(settings))

    response = client.get("/health")

    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "UP"
    assert payload["node_id"] == "axis-node-a"
    assert payload["role"] == "axis-controller"
    assert len(payload["identity_sha256"]) == 64


def test_ready_rejects_unconfigured_identity() -> None:
    client = TestClient(create_app(Settings()))

    response = client.get("/health/ready")

    assert response.status_code == 503


def test_peer_health_verifies_second_service() -> None:
    def peer(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/health"
        return httpx.Response(
            200,
            json={
                "schema": "axis.health/v1",
                "status": "UP",
                "node_id": "comercia-node-b",
                "role": "comercia-worker",
                "identity_sha256": "a" * 64,
            },
        )

    app = create_app(
        Settings(
            node_id="axis-node-a",
            role="axis-controller",
            peer_url="http://node-b:8000",
        ),
        peer_transport=httpx.MockTransport(peer),
    )
    client = TestClient(app)

    response = client.get("/peer/health")

    assert response.status_code == 200
    payload = response.json()
    assert payload["reachable"] is True
    assert payload["source_node_id"] == "axis-node-a"
    assert payload["target_node_id"] == "comercia-node-b"
    assert payload["target_role"] == "comercia-worker"
    assert len(payload["payload_sha256"]) == 64
