"""API route definitions."""
from typing import Optional
from fastapi import APIRouter, Query
from src.api.models import HelloResponse, HealthResponse

router = APIRouter()


@router.get(
    "/hello",
    response_model=HelloResponse,
    summary="Return Hello World or Personalized Greeting",
    description="Returns a greeting message in JSON format. Optionally accepts a name parameter for personalization."
)
async def hello(
    name: Optional[str] = Query(
        None,
        max_length=100,
        description="Optional name for personalized greeting",
        example="Alice"
    )
) -> HelloResponse:
    """Return hello world message or personalized greeting."""
    if name and name.strip():
        return HelloResponse(message=f"Hello, {name.strip()}!")
    return HelloResponse(message="Hello, world!")


@router.get(
    "/health",
    response_model=HealthResponse,
    summary="Health Check",
    description="Returns the health status of the API"
)
async def health() -> HealthResponse:
    """Return API health status."""
    return HealthResponse(status="ok")
