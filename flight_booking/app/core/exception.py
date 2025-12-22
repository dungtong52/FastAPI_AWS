from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi import HTTPException
from starlette.status import HTTP_500_INTERNAL_SERVER_ERROR


# Bắt HTTPException → trả JSON chuẩn
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"success": False, "detail": exc.detail},
    )

# Bắt Exception khác → trả 500 Internal Server Error
async def generic_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=HTTP_500_INTERNAL_SERVER_ERROR,
        content={"success": False, "detail": "Internal Server Error"},
    )