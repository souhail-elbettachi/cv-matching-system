# CV Matching System

[![tests](https://github.com/souhail-elbettachi/cv-matching-system/actions/workflows/tests.yml/badge.svg)](https://github.com/souhail-elbettachi/cv-matching-system/actions/workflows/tests.yml)

Application web qui compare un CV (PDF) à une offre d'emploi. Elle donne un score de
similarité et liste les termes de l'offre présents ou absents du CV.

![Analyse d'un CV fictif](docs/images/analyse.png)

## Fonctionnement

1. Le texte du PDF est extrait avec PyMuPDF ; l'application ne conserve pas le CV.
2. Le texte est normalisé (minuscules, accents, mots vides) en gardant `c++`, `c#` ou `node.js`.
3. Le CV et l'offre sont vectorisés avec TF-IDF, puis comparés par similarité cosinus.
4. Le nom du fichier et le score sont gardés dans une base SQLite locale.

## Installation

    git clone https://github.com/souhail-elbettachi/cv-matching-system.git
    cd cv-matching-system
    python -m venv .venv
    source .venv/bin/activate        # Windows : .venv\Scripts\activate
    pip install -r requirements.txt
    python run.py

Puis ouvrir http://127.0.0.1:5000.

## API

`POST /analyze` (`multipart/form-data`) avec `cv_file` et `job_description` :

    curl -F cv_file=@cv.pdf -F "job_description=Développeur Python Flask Docker" \
         http://127.0.0.1:5000/analyze

La réponse JSON contient `match_score`, `common_terms`, `missing_terms` et `message`.

## Tests

    python -m pytest

## Organisation

| Dossier | Rôle |
|---|---|
| `app/` | application Flask, extraction PDF, base de données, interface |
| `ml/` | nettoyage du texte et calcul de similarité |
| `tests/` | tests unitaires et tests de l'API |

## Limites

- TF-IDF compare des mots, pas leur sens : « ML » et « machine learning » ne sont pas rapprochés.
- Le score sert à comparer des CV sur une même offre ; ce n'est pas une probabilité d'embauche.
- Les CV scannés (images) ne sont pas lus, faute d'OCR.

## Auteur

Souhail El Bettachi, Master Big Data & Intelligence Artificielle, Université Ibn Tofail
