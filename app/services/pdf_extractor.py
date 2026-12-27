import pymupdf


class PDFIllisible(ValueError):
    """Le fichier n'est pas un PDF exploitable."""


def extract_text_from_pdf(contenu: bytes) -> str:
    try:
        with pymupdf.open(stream=contenu, filetype="pdf") as doc:
            texte = "\n".join(page.get_text() for page in doc)
    except Exception as erreur:
        raise PDFIllisible("Le fichier n'est pas un PDF valide.") from erreur
    if not texte.strip():
        raise PDFIllisible("Aucun texte trouvé : le PDF est probablement un scan.")
    return texte
