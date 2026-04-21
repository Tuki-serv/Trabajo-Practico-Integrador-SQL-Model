from sqlmodel import SQLModel
from datetime import datetime
from pydantic import Field

# 1. Base: Lo único que el cliente tiene permitido enviarnos
class VentaBase(SQLModel):
    producto_id: int = Field(..., gt=0, examples=[1])
    cantidad: int = Field(..., gt=0, examples=[2])

# 2. Create: Lo que validamos en el endpoint POST
class VentaCreate(VentaBase):
    pass

# 3. Response: El "ticket" de venta que le devolvemos al cliente
class VentaResponse(VentaBase):
    id: int
    precio_unitario: float
    total: float
    fecha: datetime