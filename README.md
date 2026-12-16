# Python Junior Portfolio

Учебный проект: записная книжка с REST API на FastAPI + SQLite.

## Стек
- Python 3.13
- FastAPI, Uvicorn
- SQLite (sqlite3)
- pytest, httpx

## Запуск
1. Создать venv: `python -m venv venv`
2. Активировать: `venv\Scripts\activate` (Windows) / `source venv/bin/activate` (Linux/Mac)
3. Установить зависимости: `pip install -r requirements.txt`
4. Запустить сервер: `uvicorn main:app --reload`
5. Открыть документацию: http://127.0.0.1:8000/docs

## Тесты
`pytest test_main.py -v`

## Эндпоинты
- `GET /` — приветствие
- `GET /notes` — список заметок
- `POST /notes` — добавить заметку (`{"text": "..."}`)
- `DELETE /notes/{id}` — удалить заметку