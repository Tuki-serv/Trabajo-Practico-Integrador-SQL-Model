from typing import List, Optional
from fastapi import HTTPException, status
from sqlmodel import Session, select

from app.models.venta import Venta
from app.schemas.venta import VentaCreate

from app.service import producto as producto_services
from app.service.proviprovisional_repository import _save

def create_venta(session: Session, data: VentaCreate) -> Venta:
    producto = producto_services.get_product_by_id(session, data.producto_id)
    
    if not producto.activo:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="No se puede vender un producto inactivo"
        )

    if producto.stock < data.cantidad:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f"Stock insuficiente. Stock actual: {producto.stock}"
        )

    producto.stock -= data.cantidad

    total_venta = producto.precio * data.cantidad

    nueva_venta = Venta(
        producto_id=producto.id,
        cantidad=data.cantidad,
        precio_unitario=producto.precio,
        total=total_venta
    )

    return _save(session, nueva_venta)

def get_all_ventas(session: Session, producto_id: Optional[int], skip: int, limit: int) -> List[Venta]:
    statement = select(Venta)
    
    if producto_id:
        statement = statement.where(Venta.producto_id == producto_id)
        
    statement = statement.offset(skip).limit(limit)
    
    return session.exec(statement).all()