from sqlmodel import SQLModel, Field
from typing import Optional

class Producto(SQLModel, table=True):
    # ID técnico generado por Postgres
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # Datos de la entidad
    nombre: str
    categoria: str  # Acá se guarda el código (ej: "MUE-01")
    precio: float
    stock: int
    stock_minimo: int
    activo: bool = Field(default=True)