from fastapi import FastAPI

app = FastAPI(title="K-ACCES", version="0.1.0")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"project": "K-ACCES", "status": "ok"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}
