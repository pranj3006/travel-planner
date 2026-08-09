from fastapi import FastAPI, Request
from starlette.responses import JSONResponse

from app.api.router import router as api_router
from app.core.config import settings
from app.core.logger import configure_logging, logger
from app.core.lifespan import lifespan

configure_logging(settings)

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
)
app.include_router(api_router, prefix="/api")


@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(
        "Incoming request",
        extra={"method": request.method, "path": request.url.path},
    )
    try:
        response = await call_next(request)
    except Exception:
        logger.exception(
            "Unhandled exception during request",
            extra={"method": request.method, "path": request.url.path},
        )
        raise

    logger.info(
        "Completed request",
        extra={
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
        },
    )
    return response


@app.exception_handler(Exception)
async def unhandled_exception_handler(request: Request, exc: Exception):
    logger.exception(
        "Unhandled exception",
        extra={"method": request.method, "path": request.url.path},
    )
    return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})


@app.get("/")
def root():
    logger.info("Root endpoint requested")
    return {"message": "travel-planner-system is running"}
