from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Привет, это мой первый API!"}

def test_get_notes():
    response = client.get("/notes")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_create_note():
    response = client.post("/notes", json={"text":"Тестовая заметка"})
    assert response.status_code == 200
    data = response.json()
    assert data["text"] == "Тестовая заметка"
    assert "id" in data
    assert "created_at" in data

def test_create_empty_note():
    response = client.post("/notes", json={"text":"  "})
    assert response.status_code == 400
    data = response.json()["detail"] == "Текст заметки не может быть пустым"

def test_delete_note():
    create = client.post("/notes", json={"text": "Удаляемая заметка"})
    note_id = create.json()["id"]

    response = client.delete(f"/notes/{note_id}")
    assert response.status_code == 200

    response = client.delete(f"/notes/{note_id}")
    assert response.status_code == 404
