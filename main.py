import os

from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
async def root():
    return {"status": "ok"}


@app.get("/me")
async def me_endpoint():
    return {"pid": os.getpid()}

