# FastApiGlossary
Глоссарий терминов ВКР
# Глоссарий терминов API

REST API для управления глоссарием терминов с использованием FastAPI, Pydantic и SQLite.

## 📋 Функциональность

### Основные операции (CRUD):
- **GET /terms** - получение списка всех терминов с пагинацией
- **GET /terms/{id}** - получение информации о конкретном термине
- **GET /terms/search/{keyword}** - поиск терминов по ключевому слову
- **POST /terms** - добавление нового термина
- **PUT /terms/{id}** - обновление существующего термина
- **DELETE /terms/{id}** - удаление термина

### Дополнительные возможности:
- Фильтрация по категориям (`?category=Категория`)
- Пагинация (`?skip=0&limit=10`)
- Получение списка всех категорий (`/categories`)
- Автоматическая документация OpenAPI

## 🛠️ Технологии

- **FastAPI** - высокопроизводительный веб-фреймворк
- **Pydantic** - валидация данных и формирование схем
- **SQLAlchemy** - ORM для работы с базой данных
- **SQLite** - легковесная база данных
- **Docker** - контейнеризация приложения

## 🚀 Запуск проекта

### Локальный запуск:

```bash
# 1. Клонирование репозитория
git clone https://github.com/ваш-username/FastApiGlossary.git
cd FastApiGlossary

# 2. Создание виртуального окружения
python -m venv venv
source venv/Scripts/activate  # Windows: venv\Scripts\activate

# 3. Установка зависимостей
pip install -r requirements.txt

# 4. Запуск сервера
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
