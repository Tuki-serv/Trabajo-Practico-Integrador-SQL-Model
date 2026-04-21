from fastapi import APIRouter, Query, status
from typing import List, Optional

from database import SessionDep
from app.schemas import venta as schemas
from app.service import ventas as service

router = APIRouter(prefix="/ventas", tags=["Ventas"])

@router.post("/", response_model=schemas.VentaResponse, status_code=status.HTTP_201_CREATED)
def registrar_venta(session: SessionDep, venta: schemas.VentaCreate):
    return service.create_venta(session, venta)

@router.get("/", response_model=List[schemas.VentaResponse], status_code=status.HTTP_200_OK)
def listar_ventas(
    session: SessionDep,
    producto_id: Optional[int] = Query(None, description="Filtrar ventas por ID de producto"),
    skip: int = Query(0, ge=0), 
    limit: int = Query(10, le=50)
):
    return service.get_all_ventas(session, producto_id, skip, limit)