from fastapi import FastAPI, HTTPException

from app.routers.producto import router as producto_router
from app.routers.categoria import router as categoria_router
from app.routers.ventas import router as venta_router
from app.utils.errores import manejar_validaciones, manejar_http_exceptions 

from fastapi.exceptions import RequestValidationError


def create_app() -> FastAPI:
    app = FastAPI(
        title="API Integradora - Unidad 2",
        description="Conceptos: SQLModel, Alembic, Estructura.",
        version="2.0.0"
    )
    app.add_exception_handler(RequestValidationError, manejar_validaciones)
    app.add_exception_handler(HTTPException, manejar_http_exceptions)
    
    app.include_router(producto_router)
    app.include_router(categoria_router)
    app.include_router(venta_router)
    
    return app

app = create_app()
