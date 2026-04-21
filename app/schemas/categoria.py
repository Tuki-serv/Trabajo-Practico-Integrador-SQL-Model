from typing import Optional
from sqlmodel import SQLModel
from pydantic import Field

# 1. Base: Lo que todos los esquemas comparten
class CategoriaBase(SQLModel):
    codigo: str = Field(pattern=r"^[A-Z]{3}-\d{2}$")
    descripcion: str = Field(min_length=3)
    activo: bool = True

# 2. Create: Lo que pedimos en el POST (usa la base tal cual)
class CategoriaCreate(CategoriaBase):
    pass

# 3. Response: Lo que devolvemos (le sumamos el ID)
class CategoriaResponse(CategoriaBase):
    id: int

# 4. Update: Lo que usamos en el PATCH (todo opcional)
class CategoriaUpdate(SQLModel):
    codigo: Optional[str] = Field(default=None, pattern=r"^[A-Z]{3}-\d{2}$")
    descripcion: Optional[str] = Field(default=None, min_length=3)
    activo: Optional[bool] = None