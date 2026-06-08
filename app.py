"""
Proiect LP3 - D1-T1 Dezvoltare API.

Surse folosite:
- Dataset JSON: https://github.com/benoitvallon/100-best-books/blob/master/books.json
- Documentatie Flask: https://flask.palletsprojects.com/
- Lectie API Flask: https://programminghistorian.org/en/lessons/creating-apis-with-python-and-flask
- Scriere CSV in Python: https://www.programiz.com/python-programming/writing-csv-files

Codul de mai jos este implementat pentru cerintele proiectului si foloseste fisierul local books.json.
"""

from pathlib import Path

from flask import Flask, jsonify

from book_service import export_books_to_csv, get_authors_summary, search_books


def create_app(test_config=None):
    """Creeaza si configureaza aplicatia Flask."""
    app = Flask(__name__)
    # Afiseaza raspunsurile JSON indentate, mai usor de citit in browser.
    app.json.compact = False
    # Pastreaza caracterele speciale normale daca apar in datele returnate.
    app.json.ensure_ascii = False

    # Configurarea fisierelor folosite de aplicatie.
    app.config.from_mapping(
        BOOKS_JSON=Path("books.json"),
        BOOKS_CSV=Path("books.csv"),
        JSON_SORT_KEYS=False,
    )

    if test_config:
        app.config.update(test_config)

    @app.get("/")
    def export_all_books():
        """
        Endpoint fara parametri suplimentari.

        Conform cerintei, la apelarea API-ului fara parametri se scrie tot continutul
        fisierului JSON intr-un fisier CSV si se returneaza un mesaj de succes sau eroare.
        """
        csv_file = app.config["BOOKS_CSV"]

        if export_books_to_csv(app.config["BOOKS_JSON"], csv_file):
            return jsonify({"message": f"Informatia a fost scrisa in {csv_file.name}"})

        return jsonify({"message": f"Eroare: Nu am putut scrie informatia in {csv_file.name}"}), 500

    @app.get("/cauta/<cuvant_cautat>")
    def cauta(cuvant_cautat):
        """
        Returneaza cartile in care titlul, autorul sau tara contin cuvantul cautat.
        Cautarea nu tine cont de litere mari/mici.
        """
        rezultate = search_books(app.config["BOOKS_JSON"], cuvant_cautat)
        return jsonify(rezultate)

    @app.get("/Authors")
    @app.get("/Authors/")
    def authors():
        """
        Returneaza lista autorilor si numarul total de carti din documentul JSON.
        Ruta pastreaza numele din cerinta: /Authors/
        """
        return jsonify(get_authors_summary(app.config["BOOKS_JSON"]))

    return app


if __name__ == "__main__":
    # debug=True este util in dezvoltare: serverul reporneste automat la modificari.
    create_app().run(debug=True, port=5001)
