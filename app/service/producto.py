from typing import List
from sqlmodel import Session

from app.models.producto import Producto
from app.schemas.producto import ProductoCreate, ProductoUpdate

from app.service.proviprovisional_repository import (
    _save,
    _get_by_id,
    _get_all,
    _update,
    _delete
)

def create(session: Session, data: ProductoCreate) -> Producto:
    producto = Producto.model_validate(data)
    return _save(session, producto)

def get_product_by_id(session: Session, product_id: int) -> Producto:
    return _get_by_id(session, Producto, product_id)

def get_all_products(session: Session, skip: int, limit: int) -> List[Producto]:
    return _get_all(session, Producto, skip, limit)

def update_product(session: Session, product_id: int, data: ProductoUpdate) -> Producto:
    return _update(session, Producto, product_id, data)

def desactivate_product(session: Session, product_id: int) -> Producto:
    producto = get_product_by_id(session, product_id)
    
    producto.activo = not producto.activo
    
    return _save(session, producto)

def delete_product(session: Session, product_id) -> None:
    producto = get_product_by_id(session, product_id)
    _delete(session, Producto, product_id)
    return producto

def get_stock_status(session: Session, product_id: int) -> dict:
    producto = get_product_by_id(session, product_id)

    alerta_stock = producto.stock < producto.stock_minimo

    return {
        "stock": producto.stock,
        "bajo_stock_minimo": alerta_stock,
        "activo": producto.activo,
    }