import re

def extraire_criteres(texte):
    ville = None
    prix_max = None

    villes = ["Paris", "Lyon", "Marseille"]  # tu peux ajouter plus
    for v in villes:
        if v.lower() in texte.lower():
            ville = v

    match = re.search(r"(\d+)\s*€", texte)
    if match:
        prix_max = float(match.group(1))

    return ville, prix_max
