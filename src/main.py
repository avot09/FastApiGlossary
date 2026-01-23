from fastapi import FastAPI, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List, Optional
import logging

from .database import get_db, init_db
from . import models, schemas, crud

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Создание FastAPI приложения
app = FastAPI(
    title="Глоссарий терминов API",
    description="REST API для управления глоссарием терминов",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Инициализация базы данных при запуске
@app.on_event("startup")
def on_startup():
    init_db()
    logger.info("База данных инициализирована")

# Маршруты API
@app.get("/", tags=["Информация"])
def read_root():
    """Корневой маршрут с информацией о API"""
    return {
        "message": "Добро пожаловать в API глоссария терминов",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "terms": "/terms",
            "search": "/terms/search/{keyword}",
            "health": "/health"
        }
    }

@app.get("/health", tags=["Информация"])
def health_check():
    """Проверка работоспособности API"""
    return {"status": "healthy", "database": "SQLite"}

# Основные CRUD операции
@app.get("/terms", response_model=List[schemas.TermResponse], tags=["Термины"])
def read_terms(
    skip: int = Query(0, ge=0, description="Количество пропущенных записей"),
    limit: int = Query(100, ge=1, le=1000, description="Лимит записей"),
    category: Optional[str] = Query(None, description="Фильтр по категории"),
    db: Session = Depends(get_db)
):
    """Получение списка всех терминов с пагинацией"""
    terms = crud.get_terms(db, skip=skip, limit=limit)
    if category:
        terms = [term for term in terms if term.category == category]
    return terms

@app.get("/terms/{term_id}", response_model=schemas.TermResponse, tags=["Термины"])
def read_term(term_id: int, db: Session = Depends(get_db)):
    """Получение информации о конкретном термине по ID"""
    term = crud.get_term(db, term_id)
    if term is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Термин с ID {term_id} не найден"
        )
    return term

@app.get("/terms/search/{keyword}", response_model=List[schemas.TermResponse], tags=["Термины"])
def search_term(keyword: str, db: Session = Depends(get_db)):
    """Поиск терминов по ключевому слову (в названии или описании)"""
    terms = crud.search_terms(db, keyword)
    if not terms:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Термины по запросу '{keyword}' не найдены"
        )
    return terms

@app.post("/terms", response_model=schemas.TermResponse, tags=["Термины"])
def create_term(term: schemas.TermCreate, db: Session = Depends(get_db)):
    """Добавление нового термина"""
    existing_term = crud.get_term_by_name(db, term.term)
    if existing_term:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Термин '{term.term}' уже существует"
        )
    
    created_term = crud.create_term(db, term)
    logger.info(f"Создан новый термин: {term.term}")
    return created_term

@app.put("/terms/{term_id}", response_model=schemas.TermResponse, tags=["Термины"])
def update_term(
    term_id: int, 
    term_update: schemas.TermUpdate, 
    db: Session = Depends(get_db)
):
    """Обновление существующего термина"""
    updated_term = crud.update_term(db, term_id, term_update)
    if updated_term is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Термин с ID {term_id} не найден"
        )
    logger.info(f"Обновлен термин с ID {term_id}")
    return updated_term

@app.delete("/terms/{term_id}", tags=["Термины"])
def delete_term(term_id: int, db: Session = Depends(get_db)):
    """Удаление термина из глоссария"""
    success = crud.delete_term(db, term_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Термин с ID {term_id} не найден"
        )
    logger.info(f"Удален термин с ID {term_id}")
    return {"message": f"Термин с ID {term_id} успешно удален"}

@app.get("/categories", tags=["Категории"])
def get_categories(db: Session = Depends(get_db)):
    """Получение списка всех категорий"""
    categories = db.query(models.Term.category).distinct().all()
    return {"categories": [cat[0] for cat in categories if cat[0]]}
