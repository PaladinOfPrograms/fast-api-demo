from fastapi import APIRouter

from app.tools.math import multiply

router = APIRouter()


@router.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/greet")
def greet() -> dict[str, str]:
    return {"message": "Hello, World!"}


@router.get("/greet/{name}")
def greet_name(name: str) -> dict[str, str]:
    return {"message": f"Hello, {name}!"}


@router.get("/add")
def add(a: float, b: float) -> dict[str, float]:
    return {"result": multiply(a, b)}
