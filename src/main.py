"""FastAPI application entrypoint."""
import time
import logging
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from src.config.settings import settings
from src.api.routes import router
from src.api.models import ErrorResponse

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.LOG_LEVEL),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="A minimal API with hello and health endpoints"
)

# Include API routes
app.include_router(router)


# Request logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log each request with timing information."""
    start_time = time.time()
    
    # Generate simple trace ID from timestamp
    trace_id = f"trace-{int(start_time * 1000000)}"
    
    response = await call_next(request)
    
    duration_ms = (time.time() - start_time) * 1000
    
    logger.info(
        f"method={request.method} path={request.url.path} "
        f"status={response.status_code} duration_ms={duration_ms:.2f} "
        f"trace_id={trace_id}"
    )
    
    return response


# Error handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    """Handle HTTP exceptions with structured error response."""
    error_codes = {
        404: "not_found",
        405: "method_not_allowed",
        500: "internal_server_error"
    }
    
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(
            code=error_codes.get(exc.status_code, "error"),
            message=exc.detail
        ).model_dump()
    )


@app.exception_handler(404)
async def not_found_handler(request: Request, exc):
    """Handle 404 errors with structured response."""
    return JSONResponse(
        status_code=404,
        content=ErrorResponse(
            code="not_found",
            message="Resource not found"
        ).model_dump()
    )


@app.exception_handler(405)
async def method_not_allowed_handler(request: Request, exc):
    """Handle 405 errors with structured response."""
    return JSONResponse(
        status_code=405,
        content=ErrorResponse(
            code="method_not_allowed",
            message="Method not allowed"
        ).model_dump()
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle validation errors with structured response."""
    return JSONResponse(
        status_code=422,
        content=ErrorResponse(
            code="validation_error",
            message="Request validation failed",
            details={"errors": exc.errors()}
        ).model_dump()
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    """Handle unexpected exceptions safely."""
    logger.error(f"Unexpected error: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content=ErrorResponse(
            code="internal_server_error",
            message="An internal error occurred"
        ).model_dump()
    )
