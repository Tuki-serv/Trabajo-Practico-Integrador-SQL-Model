from sqlmodel import SQLModel, Field
from typing import Optional

class Categoria(SQLModel, table=True):
    # ID técnico generado por Postgres
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # Datos de la entidad con sus restricciones de tabla
    codigo: str = Field(index=True, unique=True)
    descripcion: str
    activo: bool = Field(default=True)