import io

import pymupdf
import pytest

from app import create_app
from app.database.models import Analysis
from ml.preprocess import clean_text
from ml.similarity import analyser


def pdf(texte):
    doc = pymupdf.open()
    page = doc.new_page()
    if texte:
        page.insert_text((72, 72), texte)
    return doc.tobytes()


@pytest.fixture
def app(tmp_path):
    return create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": f"sqlite:///{tmp_path}/t.db"})


def envoyer(app, contenu, offre="Python Flask Docker", nom="cv.pdf"):
    return app.test_client().post(
        "/analyze", data={"cv_file": (io.BytesIO(contenu), nom), "job_description": offre}
    )


def test_nettoyage_garde_les_noms_techniques():
    assert clean_text("Développeur C++, C# et Node.js.") == "developpeur c++ c# node.js"
    assert clean_text("API d'analyse avec scikit-learn, langage C") == "api analyse scikit-learn langage c"


def test_score_identique_et_sans_rapport():
    assert analyser("python flask", "python flask")["score"] == 100
    assert analyser("python flask", "cuisine patisserie")["score"] == 0


def test_cv_pertinent_mieux_note():
    offre = "Développeur Python Flask Docker"
    assert analyser("Python Flask SQL", offre)["score"] > analyser("Java Spring", offre)["score"]


def test_page_accueil(app):
    assert app.test_client().get("/").status_code == 200


def test_analyse_complete(app):
    reponse = envoyer(app, pdf("Python Flask SQL"))
    assert reponse.status_code == 200
    assert reponse.json["common_terms"] == ["flask", "python"]
    assert reponse.json["missing_terms"] == ["docker"]
    with app.app_context():
        assert Analysis.query.count() == 1


def test_nom_de_fichier_malveillant(app):
    assert envoyer(app, pdf("Python"), nom="../../evil.pdf").status_code == 200
    with app.app_context():
        assert "/" not in Analysis.query.one().file_name


@pytest.mark.parametrize("contenu", [b"pas un pdf", pdf("")])
def test_pdf_inexploitable(app, contenu):
    assert envoyer(app, contenu).status_code == 422


def test_donnees_manquantes(app):
    assert app.test_client().post("/analyze").status_code == 400
    assert envoyer(app, pdf("Python"), offre=" ").status_code == 400
