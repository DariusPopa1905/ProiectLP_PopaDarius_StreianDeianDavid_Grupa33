# ProiectLP_PopaDarius_StreianDeianDavid_Grupa33

**Echipa: 33-E7**

* **Studenți:** POPA DARIUS, STREIAN DAVID-DEIAN
* **Tema proiect:** D1-T1 | Dezvoltare API

## Descriere Proiect

Prezentul proiect este realizat în cadrul disciplinei Limbaje de Programare 3 și are ca obiectiv principal implementarea unui REST API în Python care să interacționeze cu un set de date în format JSON.

Obiectivul de bază este realizarea unui serviciu web capabil să parseze, să filtreze și să exporte date dintr-un document ce conține cele mai bune 100 de cărți din toate timpurile, asigurând o logică fără erori în interacțiunea cu utilizatorul.

## Obiective Principale

* **Implementarea Funcțională:** Dezvoltarea rutei principale de export, a filtrelor de căutare și a metodelor de agregare statistice.
* **Procesare Structurată a Datelor:** Manipularea datelor din format text nestructurat sau semi-structurat (JSON) în fișiere tabelare indexate (CSV).
* **Normalizarea Textului:** Implementarea algoritmilor de eliminare a diacriticelor pentru asigurarea unei acurateți ridicate la filtrare.
* **Managementul Versiunilor:** Utilizarea GIT/GITHUB pentru gestionarea istoricului modificărilor și organizarea eficientă a fișierelor.

## Cerințe Minimale Tehnice

1. **Framework Flask:** Scrierea rutei de bază care citește fișierul `books.json` și generează documentul `books.csv` cu mesaje de eroare specifice în caz de eșec.
2. **Filtrare Avansată:** Maparea unei adrese dinamice de tipul `/cauta/<cuvant_cautat>` care returnează obiectele potrivite indiferent de caz (case-insensitive).
3. **Agregare JSON:** Extragerea listei unice de autori din colecție și calcularea numărului global de înregistrări.

## Logica API-ului

* **Export JSON în CSV:** La apelarea API-ului fără parametri suplimentari (`/`), aplicația preia câmpurile primului obiect JSON ca antet și scrie liniile de date prin structuri `csv.DictWriter`.
* **Mecanism de Căutare:** Programul preia șirul căutat, normalizează caracterele Unicode în ASCII simplu și compară subșirul în câmpurile `title`, `author` și `country`.
* **Sursă Date:** Interacțiunea se realizează local pe baza setului de date standardizat furnizat în documentul `books.json`.

## Tehnologii Utilizate

* **Limbaj:** Python
* **Framework Web:** Flask (Werkzeug WSGI)
* **Testare:** pytest Framework
* **Versionare:** Git / GitHub

