import asyncio

from httpx import ASGITransport, AsyncClient, Response

from app.main import app


def request(method: str, path: str, **kwargs: object) -> Response:
    async def send() -> Response:
        transport = ASGITransport(app=app)
        async with AsyncClient(transport=transport, base_url="http://test") as client:
            return await client.request(method, path, **kwargs)

    return asyncio.run(send())


def test_health() -> None:
    response = request("GET", "/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "graph-engine-debugger",
        "version": "0.1.0",
    }


def test_graph_snapshot_is_explicitly_synthetic() -> None:
    response = request("GET", "/api/v1/graph")
    assert response.status_code == 200
    payload = response.json()
    assert payload["data_mode"] == "synthetic"
    assert payload["verified"] is False
    assert payload["metrics"]["vertices"] == 21


def test_debug_run_returns_trace_without_claiming_verification() -> None:
    response = request(
        "POST",
        "/api/v1/runs",
        json={
            "problem": "cvrptw",
            "algorithm": "leiden",
            "seed": 7,
            "time_limit_seconds": 10,
            "weights": {
                "client": 0.35,
                "producer": 0.20,
                "transport": 0.35,
                "platform": 0.10,
            },
        },
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "completed"
    assert payload["data_mode"] == "synthetic"
    assert payload["verified"] is False
    assert "seed=7" in payload["trace"]


def test_objective_weights_must_sum_to_one() -> None:
    response = request(
        "POST",
        "/api/v1/runs",
        json={"weights": {"client": 0.5, "producer": 0.5, "transport": 0.5, "platform": 0.5}},
    )
    assert response.status_code == 422

