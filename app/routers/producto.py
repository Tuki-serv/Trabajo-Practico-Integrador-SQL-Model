from fastapi import APIRouter, Path, Query, status
from typing import List

from database import SessionDep
from app.schemas import producto as schemas
from app.service import producto as service

router = APIRouter(prefix="/productos", tags=["Productos"])

# ---------------------------------------------------------
# ALTA DE PRODUCTO
# Método: POST | Endpoint: /productos | Estado: 201 Created
# ---------------------------------------------------------
@router.post(
    "/", response_model=schemas.ProductoResponse, status_code=status.HTTP_201_CREATED
)
def alta_producto(session: SessionDep, producto: schemas.ProductoCreate):
    return service.create(session, producto)

# ---------------------------------------------------------
# LISTAR PRODUCTOS
# Método: GET | Endpoint: /productos | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/", response_model=List[schemas.ProductoResponse], status_code=status.HTTP_200_OK
)
def listar_productos(session: SessionDep, skip: int = Query(0, ge=0), limit: int = Query(10, le=50)):
    return service.get_all_products(session, skip, limit)

# ---------------------------------------------------------
# DETALLE DE PRODUCTO
# Método: GET | Endpoint: /productos/{id} | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/{id}", response_model=schemas.ProductoResponse, status_code=status.HTTP_200_OK
)
def detalle_producto(session: SessionDep, id: int = Path(..., gt=0)):
    return service.get_product_by_id(session, id)

# ---------------------------------------------------------
# ACTUALIZACIÓN (Reemplazo con ProductoUpdate)
# Método: PUT | Endpoint: /productos/{id} | Estado: 200 OK
# ---------------------------------------------------------
@router.put(
    "/{id}", response_model=schemas.ProductoResponse, status_code=status.HTTP_200_OK
)
def actualizar_producto(session: SessionDep, producto_update: schemas.ProductoUpdate, id: int = Path(..., gt=0)):
    return service.update_product(session, id, producto_update)

# ---------------------------------------------------------
# BORRADO LÓGICO (Desactivar)
# Método: PUT | Endpoint: /productos/{id}/desactivar | Estado: 200 OK
# ---------------------------------------------------------
@router.put(
    "/{id}/desactivar",
    response_model=schemas.ProductoResponse,
    status_code=status.HTTP_200_OK,
)
def borrado_logico(session: SessionDep, id: int = Path(..., gt=0)):
    return service.desactivate_product(session, id)

# ---------------------------------------------------------
# BORRADO FÍSICO (Eliminar de la BD)
# Método: DELETE | Endpoint: /productos/{id} | Estado: 200 OK
# ---------------------------------------------------------
@router.delete(
    "/{id}",
    response_model=schemas.ProductoResponse,
    status_code=status.HTTP_200_OK
)
def delete_producto(session: SessionDep, id: int = Path(..., gt=0)):
    return service.delete_product(session, id)

# ---------------------------------------------------------
# CONSULTAR STOCK (Lógica de Negocio)
# Método: GET | Endpoint: /productos/{id}/stock | Estado: 200 OK
# ---------------------------------------------------------
@router.get(
    "/{id}/stock",
    response_model=schemas.ProductoStockResponse,
    status_code=status.HTTP_200_OK,
)
def consultar_stock(session: SessionDep, id: int = Path(..., gt=0)):
    return service.get_stock_status(session, id)