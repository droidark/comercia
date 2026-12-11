from typing import Literal

from pydantic import BaseModel, Field, model_validator


class ObjectiveWeights(BaseModel):
    client: float = Field(0.35, ge=0, le=1)
    producer: float = Field(0.20, ge=0, le=1)
    transport: float = Field(0.35, ge=0, le=1)
    platform: float = Field(0.10, ge=0, le=1)

    @model_validator(mode="after")
    def weights_sum_to_one(self) -> "ObjectiveWeights":
        total = self.client + self.producer + self.transport + self.platform
        if abs(total - 1.0) > 1e-9:
            raise ValueError("objective weights must sum to 1")
        return self


class DebugRunRequest(BaseModel):
    problem: Literal["cvrptw", "assignment", "cluster"] = "cvrptw"
    algorithm: Literal["leiden", "louvain", "spectral"] = "leiden"
    seed: int = Field(42, ge=0)
    time_limit_seconds: int = Field(30, ge=1, le=3600)
    weights: ObjectiveWeights = Field(default_factory=ObjectiveWeights)


class DebugRunResponse(BaseModel):
    execution_id: str
    status: Literal["completed"]
    data_mode: Literal["synthetic"]
    verified: bool
    message: str
    objective_mxn: int
    trace: list[str]

