import re
import unicodedata

# Mots vides français et anglais, sans accents (le texte est normalisé avant le filtre).
MOTS_VIDES = frozenset(
    """
    a afin ai ainsi alors au aux avec avoir bien ce ces cet cette chez comme dans de des donc
    du elle en entre est et etre eu il ils je la le les leur leurs lors lui mais meme mes mon
    ne nos notre nous on ont ou par pas plus pour pouvoir qu que qui sa sans se ses si son sont
    sous sur ta tes ton tous tout toute toutes tres tu un une vers vos votre vous
    stage appreciee apprecie connaissance connaissances competence competences
    recherche recherchons cherche cherchons poste profil offre mission missions candidat
    an and are as at be by for from has have in is it its of on or our that the their they
    this to we will with you your
    """.split()
)


def clean_text(text: str) -> str:
    """Minuscules, sans accents ; garde les noms comme c++, c#, node.js scikit-learn ou ci/cd."""
    text = unicodedata.normalize("NFKD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"[^a-z0-9+#./-]+", " ", text)
    mots = (mot.strip("./-") for mot in text.split())
    # Les lettres seules (« d'une » -> « d ») sont du bruit, sauf les langages C et R.
    return " ".join(m for m in mots if m and (len(m) > 1 or m in "cr") and m not in MOTS_VIDES)
