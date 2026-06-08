"""
Functii ajutatoare pentru lucrul cu fisierul books.json.

Sursa datasetului:
https://github.com/benoitvallon/100-best-books/blob/master/books.json
"""

import csv
import json
import unicodedata


def load_books(json_path):
    """Citeste fisierul JSON si returneaza lista de carti."""
    with open(json_path, "r", encoding="utf-8") as file:
        return json.load(file)


def remove_diacritics(value):
    """Transforma textul cu diacritice in text ASCII simplu."""
    if not isinstance(value, str):
        return value

    normalized = unicodedata.normalize("NFKD", value)
    return normalized.encode("ascii", "ignore").decode("ascii")


def normalize_book(book):
    """Returneaza o copie a cartii in care valorile text nu au diacritice."""
    return {key: remove_diacritics(value) for key, value in book.items()}


def export_books_to_csv(json_path, csv_path):
    """
    Scrie continutul fisierului JSON intr-un fisier CSV.

    Returneaza True daca operatia a reusit si False daca apare o eroare.
    """
    try:
        books = load_books(json_path)

        if not books:
            return False

        # Folosim cheile primului obiect JSON ca antet pentru fisierul CSV.
        fieldnames = list(books[0].keys())

        with open(csv_path, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(books)

        return True
    except (OSError, json.JSONDecodeError, TypeError):
        return False


def search_books(json_path, search_word):
    """Cauta un cuvant in campurile title, author si country."""
    books = load_books(json_path)
    normalized_word = remove_diacritics(search_word).casefold()
    results = []

    for book in books:
        title = remove_diacritics(str(book.get("title", ""))).casefold()
        author = remove_diacritics(str(book.get("author", ""))).casefold()
        country = remove_diacritics(str(book.get("country", ""))).casefold()

        if normalized_word in title or normalized_word in author or normalized_word in country:
            results.append(normalize_book(book))

    return results


def get_authors_summary(json_path):
    """Returneaza autorii unici si numarul total de carti din fisier."""
    books = load_books(json_path)
    authors = []

    for book in books:
        author = book.get("author", "Autor necunoscut")
        author = remove_diacritics(author)
        if author not in authors:
            authors.append(author)

    return {
        "numar_carti": len(books),
        "autori": authors,
    }
