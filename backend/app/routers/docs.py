from fastapi import APIRouter, Request
from fastapi.openapi.docs import get_redoc_html, get_swagger_ui_html
from fastapi.responses import FileResponse

from app.core.config import STATIC_DIR

router = APIRouter(include_in_schema=False)


def _root_path(request: Request) -> str:
    return request.scope.get("root_path", "").rstrip("/")


@router.get("/favicon.png")
def favicon():
    return FileResponse(STATIC_DIR / "favicon.png", media_type="image/png")


@router.get("/docs")
def swagger_ui(request: Request):
    root = _root_path(request)
    return get_swagger_ui_html(
        openapi_url=f"{root}{request.app.openapi_url}",
        title=f"{request.app.title} - Swagger UI",
        swagger_favicon_url=f"{root}/favicon.png",
    )


@router.get("/redoc")
def redoc(request: Request):
    root = _root_path(request)
    return get_redoc_html(
        openapi_url=f"{root}{request.app.openapi_url}",
        title=f"{request.app.title} - ReDoc",
        redoc_favicon_url=f"{root}/favicon.png",
    )
