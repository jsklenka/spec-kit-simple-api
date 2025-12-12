"""API route definitions."""
from fastapi import APIRouter
from src.api.models import HelloResponse, HealthResponse

router = APIRouter()


@router.get(
    "/hello",
    response_model=HelloResponse,
    summary="Return Hello World",
    description="Returns a greeting message in JSON format"
)
async def hello() -> HelloResponse:
    """Return hello world message."""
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
