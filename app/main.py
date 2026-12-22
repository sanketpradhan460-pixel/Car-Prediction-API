import logging
from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator
from app.api import routes_auth, routes_predict
from app.middleware.logging_middleware import LoggingMiddleware
from app.core.exceptions import register_exception_handler
from app.core.config import settings

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

app = FastAPI(title=settings.PROJECT_NAME)

# Register middleware
app.add_middleware(LoggingMiddleware)

# Register routers
app.include_router(routes_auth.router, tags=["auth"])
app.include_router(routes_predict.router, tags=["prediction"])


@app.get("/", tags=["health"])
def root():
    return {
        "message": f"{settings.PROJECT_NAME} is running",
        "docs": "/docs",
        "redoc": "/redoc",
        "health": "/health",
    }


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}


# Monitoring with Prometheus
Instrumentator().instrument(app).expose(app)

# Register global exception handler
register_exception_handler(app)

