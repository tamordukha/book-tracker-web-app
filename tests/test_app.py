import pytest
from app import app, books

@pytest.fixture
def client():
    app.testing = True
    client = app.test_client()

    # очищаем данные перед каждым тестом
    books.clear()
    return client


def test_index_page(client):
    response = client.get("/")
    assert response.status_code == 200


def test_add_book_post(client):
    response = client.post("/add", data={
        "title": "Test Book",
        "author": "Test Author",
        "status": "Reading",
        "rating": "5",
        "notes": "Test notes"
    })

    # после POST идёт редирект на /
    assert response.status_code == 302
    assert len(books) == 1
    assert books[0]["title"] == "Test Book"

def test_edit_book_post(client):
    books.append({
        "id": 1,
        "title": "Old title",
        "author": "Old author",
        "status": "reading",
        "rating": "3",
        "notes": ""
    })

    response = client.post("/edit/1", data={
        "title": "New title",
        "author": "New author",
        "status": "done",
        "rating": "5",
        "notes": "Updated"
    })

    assert response.status_code == 302
    assert books[0]["title"] == "New title"
    assert books[0]["status"] == "done"
    assert books[0]["notes"] == "Updated"

def test_delete_book(client):
    books.append({
        "id": 1,
        "title": "Test",
        "author": "Author",
        "status": "reading",
        "rating": "4",
        "notes": ""
    })

    response = client.get("/delete/1")

    assert response.status_code == 302   # redirect
    assert len(books) == 0               # книга удалена


