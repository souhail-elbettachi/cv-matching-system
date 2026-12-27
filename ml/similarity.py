from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from ml.preprocess import clean_text


def analyser(cv: str, offre: str, nb_termes: int = 10) -> dict:
    """Compare un CV et une offre : score (0 à 100), termes communs et termes manquants."""
    cv, offre = clean_text(cv), clean_text(offre)
    if not cv or not offre:
        return {"score": 0.0, "communs": [], "manquants": []}

    vectorizer = TfidfVectorizer(token_pattern=r"\S+", sublinear_tf=True)
    matrice = vectorizer.fit_transform([cv, offre])
    score = round(float(cosine_similarity(matrice[0], matrice[1])[0, 0]) * 100, 2)

    termes = vectorizer.get_feature_names_out()
    poids_cv, poids_offre = matrice.toarray()
    ordre = sorted(range(len(termes)), key=lambda i: (-poids_offre[i], termes[i]))
    dans_offre = [i for i in ordre if poids_offre[i] > 0]
    return {
        "score": score,
        "communs": [str(termes[i]) for i in dans_offre if poids_cv[i] > 0][:nb_termes],
        "manquants": [str(termes[i]) for i in dans_offre if poids_cv[i] == 0][:nb_termes],
    }
