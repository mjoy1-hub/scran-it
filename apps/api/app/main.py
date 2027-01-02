import os
from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Scran It API")


class Health(BaseModel):
    status: Literal["ok"] = "ok"
    version: str


@app.get("/health")
def health() -> Health:
    # The image build sets APP_VERSION to the commit, so we can prove which build is live.
    return Health(version=os.environ.get("APP_VERSION", "dev"))
