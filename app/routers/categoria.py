from fastapi import APIRouter, Path, Query, status
from typing import List

from database import SessionDep
from app.schemas.categoria import CategoriaCreate, CategoriaResponse, CategoriaUpdate
from app.service import categoria as service

router = APIRouter(prefix="/categorias", tags=["Categorías"])


@router.post(
    "/", response_model=CategoriaResponse, status_code=status.HTTP_201_CREATED
)
def alta_categoria(session: SessionDep, categoria: CategoriaCreate):
    return service.create(session, categoria)


@router.get(
    "/", response_model=List[CategoriaResponse], status_code=status.HTTP_200_OK
)
def listar_categorias(session: SessionDep, skip: int = Query(0), limit: int = Query(10)):
    return service.get_all_categories(session, skip, limit)


@router.get(
    "/{id}", response_model=CategoriaResponse, status_code=status.HTTP_200_OK
)
def detalle_categoria(session: SessionDep,id: int = Path(..., gt=0)):
    return service.get_category_by_id(session ,id)


@router.put(
    "/{id}", response_model=CategoriaResponse, status_code=status.HTTP_200_OK
)
def actualizar_categoria(session: SessionDep, categoria_update: CategoriaUpdate, id: int = Path(..., gt=0)):
    return service.update_category(session, id, categoria_update)


@router.put(
    "/{id}/desactivar",
    response_model=CategoriaResponse,
    status_code=status.HTTP_200_OK,
)
def desactivar(session: SessionDep,id: int = Path(..., gt=0)):
    return service.desactivate(session,id)

@router.delete(
    "/{id}",
    response_model=CategoriaResponse,
    status_code=status.HTTP_200_OK
)
def delete(session: SessionDep, id: int = Path(..., gt=0)):
    return service.delete_category(session, id)