from sqlmodel import SQLModel ,Session, select
from fastapi import HTTPException
from typing import TypeVar, Type, List

T = TypeVar("T", bound=SQLModel)

def _save(session: Session, data: T) -> T:
    # La transaccion se controla aca
    try:
        session.add(data)
        session.commit()
        session.refresh(data)
        return data
    
    except Exception:
        session.rollback()
        raise HTTPException(status_code=500, detail="Error saving to database")
    
def _get_by_id(session: Session, model: Type[T], id: int) -> T:
    data = session.get(model, id)

    if not data:
        raise HTTPException(status_code=404, detail=f"{model.__name__} not found")
    
    return data

# def _get_all(session: Session, model: Type[T]) -> List[T]:
#     statement = select(model)
#     return session.exec(statement).all()

# Esto es para cuando use paginación
def _get_all(session: Session, model: Type[T], skip: int = 0, limit: int = 10) -> List[T]:
    statement = select(model).offset(skip).limit(limit)
    return session.exec(statement).all()


def _update(session: Session, model: Type[T], id: int, update_data) -> T:
    entity = _get_by_id(session ,model ,id)

    data = update_data.model_dump(exclude_unset=True)

    for field, value in data.items():
        setattr(entity, field, value)

    return _save(session, entity)


def _delete(session: Session, model: Type[T], id: int) -> None:
    data = _get_by_id(session, model, id)

    try:
        session.delete(data)
        session.commit()
    except Exception:
        session.rollback
        raise HTTPException(status_code=500, detail="Error deleting record")