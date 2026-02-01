# FastAPI Backend (uv + Python 3.13)

This is a minimal FastAPI backend with a project-local virtual environment
managed by `uv`.

## Setup

From the project root:

```bash
uv venv --python 3.13
uv add fastapi "uvicorn[standard]"
```

## Run the server

```bash
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Endpoints

- Health: `http://localhost:8000/health`
- Docs: `http://localhost:8000/docs`
