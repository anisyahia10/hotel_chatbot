import re
from datetime import datetime

def extraire_criteres(texte):
    """
    Analyse le texte utilisateur et retourne un dictionnaire complet
    avec tous les critères extraits pour la recherche d'hôtel.
    """
    criteres = {
        "ville": None,
        "prix_min": None,
        "prix_max": None,
        "type_chambre": None,
        "nb_chambres": 1,
        "date_a": None,
        "date_depart": None,
        "nb_jours": None
    }

    texte_lower = texte.lower()

    # --- Ville ---
    villes = ["paris", "lyon", "marseille", "nice", "bordeaux", "toulouse"]
    for v in villes:
        if v in texte_lower:
            criteres["ville"] = v.capitalize()
            break

    # --- Type de chambre ---
    types_chambres = ["simple", "double", "suite", "luxe", "familiale"]
    for t in types_chambres:
        if t in texte_lower:
            criteres["type_chambre"] = t.capitalize()
            break

    # --- Nombre de chambres ---
    match = re.search(r"(\d+)\s*chambre", texte_lower)
    if match:
        criteres["nb_chambres"] = int(match.group(1))

    # --- Prix maximal ---
    match_max = re.search(r"(moins de|<|inférieur à)\s*(\d+)\s*€", texte_lower)
    if match_max:
        criteres["prix_max"] = float(match_max.group(2))

    # --- Prix minimal ---
    match_min = re.search(r"(plus de|>|supérieur à|au moins)\s*(\d+)\s*€", texte_lower)
    if match_min:
        criteres["prix_min"] = float(match_min.group(2))

    # --- Dates ---
    match_dates = re.search(r"du (\d{2}[/-]\d{2}[/-]\d{4}) au (\d{2}[/-]\d{2}[/-]\d{4})", texte_lower)
    if match_dates:
        date_a = datetime.strptime(match_dates.group(1).replace("-", "/"), "%d/%m/%Y")
        date_depart = datetime.strptime(match_dates.group(2).replace("-", "/"), "%d/%m/%Y")
        criteres["date_a"] = date_a
        criteres["date_depart"] = date_depart
        criteres["nb_jours"] = (date_depart - date_a).days

    return criteres
