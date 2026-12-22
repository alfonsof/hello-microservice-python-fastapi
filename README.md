# hello-microservice-python-fastapi

Minimal microservice in Python and FastAPI with `/health` and `/hello` endpoints, packaged in a Docker container.

## Endpoints

- `GET /health` -> `200` `{"status":"UP"}`
- `GET /hello` -> `200` `{"message":"Hello World"}`

## Run

You can run this microservice either with Docker or locally using Python and Uvicorn.

### With Docker

```bash
docker build -t hello-microservice-python-fastapi .
docker run --rm -p 8080:8080 hello-microservice-python-fastapi
```

### Locally

```bash
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

## Quick tests

```bash
curl -sf http://localhost:8080/health
curl -sf http://localhost:8080/hello
```

## License

This code is released under the MIT License. See LICENSE file.
