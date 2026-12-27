from flask import Blueprint, jsonify, render_template, request
from werkzeug.utils import secure_filename

from app.database.models import Analysis, db
from app.services.pdf_extractor import PDFIllisible, extract_text_from_pdf
from ml.similarity import analyser

bp = Blueprint("main", __name__)


@bp.get("/")
def index():
    return render_template("index.html")


@bp.post("/analyze")
def analyze():
    file = request.files.get("cv_file")
    offre = request.form.get("job_description", "").strip()

    if file is None or not file.filename:
        return jsonify({"error": "Aucun fichier CV envoyé."}), 400
    if not offre:
        return jsonify({"error": "La description de l'offre est vide."}), 400

    # Le CV est lu sans être conservé : l'application ne garde aucun document personnel.
    try:
        texte_cv = extract_text_from_pdf(file.read())
    except PDFIllisible as erreur:
        return jsonify({"error": str(erreur)}), 422

    resultat = analyser(texte_cv, offre)

    db.session.add(
        Analysis(
            file_name=(secure_filename(file.filename) or "cv.pdf")[:100],
            match_score=resultat["score"],
        )
    )
    db.session.commit()

    return jsonify(
        {
            "match_score": resultat["score"],
            "common_terms": resultat["communs"],
            "missing_terms": resultat["manquants"],
            "message": f"Similarité entre le CV et l'offre : {resultat['score']} %.",
        }
    )
