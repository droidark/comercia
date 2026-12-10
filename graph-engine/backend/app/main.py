from contextlib import asynccontextmanager
from uuid import UUID, uuid4

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .models import DebugRunRequest, DebugRunResponse


@asynccontextmanager
async def lifespan(_: FastAPI):
    yield


app = FastAPI(
    title="ComercIA Graph Engine Debugger API",
    version="0.1.0",
    description=(
        "API de depuración. Sus respuestas usan datos sintéticos y no constituyen "
        "resultados de benchmark ni una ejecución de solver."
    ),
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)


@app.get("/api/v1/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "graph-engine-debugger", "version": app.version}


@app.get("/api/v1/graph")
async def graph_snapshot() -> dict[str, object]:
    return {
        "schema_version": "debug-graph/v1",
        "data_mode": "synthetic",
        "verified": False,
        "metrics": {"vertices": 21, "edges": 32, "clusters": 4},
        "notice": "Datos sintéticos para probar la integración del depurador.",
    }


@app.post("/api/v1/runs", response_model=DebugRunResponse)
async def create_debug_run(request: DebugRunRequest) -> DebugRunResponse:
    execution_id = uuid4()
    return DebugRunResponse(
        execution_id=str(execution_id),
        status="completed",
        data_mode="synthetic",
        verified=False,
        message="Ejecución sintética terminada; no se invocó un solver.",
        objective_mxn=18_106,
        trace=[
            f"problem={request.problem}",
            f"algorithm={request.algorithm}",
            f"seed={request.seed}",
            f"execution_id={UUID(str(execution_id))}",
        ],
    )

