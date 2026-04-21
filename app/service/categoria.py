from typing import List
from sqlmodel import Session

from app.models.categoria import Categoria
from app.schemas.categoria import CategoriaCreate,CategoriaUpdate

from app.service.proviprovisional_repository import (
    _save,
    _get_by_id,
    _get_all,
    _update,
    _delete
)

def create(session: Session ,data: CategoriaCreate) -> Categoria:
    categoria = Categoria.model_validate(data)
    return _save(session,categoria)

def get_category_by_id(session: Session, category_id: int) -> Categoria:
    return _get_by_id(session, Categoria, category_id)

def get_all_categories(session: Session, skip: int, limit: int) -> List[Categoria]:
    return _get_all(session, Categoria, skip, limit)

def update_category(session: Session, category_id: int, data: CategoriaUpdate) -> Categoria:
    return _update(session, Categoria, category_id, data)

def desactivate_category(session: Session, category_id: int) -> Categoria:
    categoria = get_category_by_id(session, category_id)

    categoria.activo = not categoria.activo

    return _save(session, categoria)

def delete_category(session: Session, category_id: int) -> None:
    categoria = get_category_by_id(session, category_id)
    _delete(session, Categoria, category_id)
    return categoria