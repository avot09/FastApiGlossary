from sqlalchemy.orm import Session
from sqlalchemy import func
from . import models, schemas

def get_term(db: Session, term_id: int):
    """Получение термина по ID"""
    return db.query(models.Term).filter(models.Term.id == term_id).first()

def get_term_by_name(db: Session, term_name: str):
    """Получение термина по названию"""
    return db.query(models.Term).filter(func.lower(models.Term.term) == term_name.lower()).first()

def get_terms(db: Session, skip: int = 0, limit: int = 100):
    """Получение списка терминов с пагинацией"""
    return db.query(models.Term).offset(skip).limit(limit).all()

def create_term(db: Session, term: schemas.TermCreate):
    """Создание нового термина"""
    db_term = models.Term(**term.dict())
    db.add(db_term)
    db.commit()
    db.refresh(db_term)
    return db_term

def update_term(db: Session, term_id: int, term_data: schemas.TermUpdate):
    """Обновление существующего термина"""
    db_term = get_term(db, term_id)
    if db_term:
        update_data = term_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_term, field, value)
        db.commit()
        db.refresh(db_term)
    return db_term

def delete_term(db: Session, term_id: int):
    """Удаление термина"""
    db_term = get_term(db, term_id)
    if db_term:
        db.delete(db_term)
        db.commit()
        return True
    return False

def search_terms(db: Session, search_query: str):
    """Поиск терминов по названию или описанию"""
    search_pattern = f"%{search_query}%"
    return db.query(models.Term).filter(
        (models.Term.term.ilike(search_pattern)) |
        (models.Term.description.ilike(search_pattern))
    ).all()

