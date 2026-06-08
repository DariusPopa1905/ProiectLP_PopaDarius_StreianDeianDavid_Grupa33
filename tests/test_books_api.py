import json

import pytest

from app import create_app


@pytest.fixture()
def client(tmp_path):
    books = [
        {"author": "Jane Austen", "country": "United Kingdom", "title": "Pride and Prejudice", "year": 1813},
        {"author": "Fyodor Dostoevsky", "country": "Russia", "title": "Crime and Punishment", "year": 1866},
        {"author": "Homer", "country": "Greece", "title": "Odyssey", "year": -800},
    ]
    json_path = tmp_path / "books.json"
    csv_path = tmp_path / "books.csv"
    json_path.write_text(json.dumps(books), encoding="utf-8")

    app = create_app({"TESTING": True, "BOOKS_JSON": json_path, "BOOKS_CSV": csv_path})
    return app.test_client()


def test_root_exports_json_to_csv(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Informatia a fost scrisa in books.csv"


def test_search_by_title_author_or_country(client):
    response = client.get("/cauta/russia")

    assert response.status_code == 200
    results = response.get_json()
    assert len(results) == 1
    assert results[0]["author"] == "Fyodor Dostoevsky"


def test_authors_summary(client):
    response = client.get("/Authors/")

    assert response.status_code == 200
    data = response.get_json()
    assert data["numar_carti"] == 3
    assert "Jane Austen" in data["autori"]


def test_authors_summary_without_trailing_slash(client):
    response = client.get("/Authors")

    assert response.status_code == 200
    assert response.get_json()["numar_carti"] == 3
