import os
from fastapi import FastAPI

app = FastAPI(title="hello-microservice-python-fastapi")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "UP"}


@app.get("/hello")
def hello() -> dict[str, str]:
    return {"message": "Hello World"}


if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "8080"))
    uvicorn.run("app.main:app", host="0.0.0.0", port=port)
    