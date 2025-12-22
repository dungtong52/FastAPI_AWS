import logging
from fastapi import FastAPI, HTTPException
from app.core.exception import generic_exception_handler, http_exception_handler
from app.core.middleware import LoggingMiddleware
from app.core.config import settings
from app.api.routes import api_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

app = FastAPI(title=settings.APP_NAME)

# Middleware
app.add_middleware(LoggingMiddleware)

# Exception handlers
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

# API router
app.include_router(api_router, prefix="/api/v1")