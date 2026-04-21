from typing import Optional
from sqlmodel import SQLModel
from pydantic import Field

# 1. Base: Con todas las validaciones estrictas
class ProductoBase(SQLModel):
    nombre: str = Field(..., examples=["Silla de Oficina"])
    categoria: str = Field(..., pattern=r"^[A-Z]{3}-\d{2}$", examples=["MUE-01"])
    precio: float = Field(gt=0, examples=[150.50])
    stock: int = Field(ge=0, examples=[20])
    stock_minimo: int = Field(ge=0, examples=[5])
    activo: bool = True

# 2. Create: Lo que envía el cliente
class ProductoCreate(ProductoBase):
    pass

# 3. Response: Lo que devolvemos (incluye el ID)
class ProductoResponse(ProductoBase):
    id: int

# 4. Update: Todo opcional, pero manteniendo las validaciones
class ProductoUpdate(SQLModel):
    nombre: Optional[str] = None
    categoria: Optional[str] = Field(None, pattern=r"^[A-Z]{3}-\d{2}$")
    precio: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    stock_minimo: Optional[int] = Field(None, ge=0)
    activo: Optional[bool] = None

# 5. Schema específico para el endpoint de stock
class ProductoStockResponse(SQLModel):
    stock: int
    bajo_stock_minimo: bool
    activo: bool