from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Venta(SQLModel, table=True):
    # ID técnico generado por Postgres
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # Clave foránea que lo conecta con la tabla 'producto'
    producto_id: int = Field(foreign_key="producto.id")
    cantidad: int
    
    # Datos que tu servicio va a calcular y guardar en la BD
    precio_unitario: float
    total: float
    # Genera la fecha automáticamente en el momento que se inserta
    fecha: datetime = Field(default_factory=datetime.now)