"""Response models for API endpoints."""
from pydantic import BaseModel


class HelloResponse(BaseModel):
    """Response model for /hello endpoint."""
    message: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "message": "Hello, world!"
            }
        }


class HealthResponse(BaseModel):
    """Response model for /health endpoint."""
    status: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "ok"
            }
        }


class ErrorResponse(BaseModel):
    """Structured error response."""
    code: str
    message: str
    details: dict | None = None
    
    class Config:
        json_schema_extra = {
            "example": {
                "code": "not_found",
                "message": "Resource not found"
            }
        }
