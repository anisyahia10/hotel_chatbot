import re
from datetime import datetime
import sqlite3

DB_PATH = "data/hotel.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def parse_date_token(token):
    for fmt in ("%d/%m/%Y", "%d-%m-%Y"):
        try:
            return datetime.strptime(token.replace("-", "/"), fmt)
        except:
            pass
    return None

def fetch_dynamic_data():
    """Récupère dynamiquement les villes, hôtels et types de chambres depuis la DB"""
    conn = get_connection()
    c = conn.cursor()
    
    c.execute("SELECT DISTINCT VILLEHO FROM HOTELS")
    villes = [row[0].lower() for row in c.fetchall()]
    
    c.execute("SELECT DISTINCT NOMTY FROM TYPESCHAMBRE")
    types_chambres = [row[0].lower() for row in c.fetchall()]
    
    c.execute("SELECT NOMHO FROM HOTELS")
    hotels_noms = [row[0].lower() for row in c.fetchall()]
    
    conn.close()
    return villes, types_chambres, hotels_noms

def extraire_criteres(texte):
    criteres = {
        "ville": None,
        "hotel_name": None,
        "prix_min": None,
        "prix_max": None,
        "type_chambre": None,
        "nb_chambres": 1,
        "date_a": None,
        "date_depart": None,
        "nb_jours": None,
        "question_speciale": None
    }

    t = texte.lower()

    # --- Charger dynamiquement les données ---
    villes, types_chambres, hotels_noms = fetch_dynamic_data()

    # --- Hotel name ---
    for h in hotels_noms:
        if h in t:
            criteres["hotel_name"] = h.title()
            break

    # --- Ville ---
    for v in villes:
        if v in t:
            criteres["ville"] = v.title()
            break

    # --- Type de chambre ---
    for typ in types_chambres:
        if typ in t:
            criteres["type_chambre"] = typ.title()
            break

    # --- Nombre de chambres ---
    m = re.search(r"(\d+)\s*chambres?\b", t)
    if m:
        criteres["nb_chambres"] = int(m.group(1))

    # --- Prix ---
    m_between = re.search(r"entre\s+(\d+)\s*€\s+et\s+(\d+)\s*€", t)
    if m_between:
        criteres["prix_min"] = float(m_between.group(1))
        criteres["prix_max"] = float(m_between.group(2))
    else:
        m_max = re.search(r"(moins de|inférieur à|<)\s*(\d+)\s*€", t)
        if m_max:
            criteres["prix_max"] = float(m_max.group(2))
        m_min = re.search(r"(plus de|supérieur à|au moins|>)\s*(\d+)\s*€", t)
        if m_min:
            criteres["prix_min"] = float(m_min.group(2))

    # --- Dates ---
    m_dates = re.search(r"du\s+(\d{2}[/-]\d{2}[/-]\d{4})\s+au\s+(\d{2}[/-]\d{2}[/-]\d{4})", t)
    if m_dates:
        d1 = parse_date_token(m_dates.group(1))
        d2 = parse_date_token(m_dates.group(2))
        if d1 and d2:
            criteres["date_a"] = d1
            criteres["date_depart"] = d2
            criteres["nb_jours"] = (d2 - d1).days

    # --- Questions spéciales ---
    if re.search(r"(plus réservé|populaire|top|les plus réservés)", t):
        criteres["question_speciale"] = "top_hotels"
    if re.search(r"\b(disponib|libre|disponibilit)\b", t):
        criteres["question_speciale"] = "disponibilite"
    if re.search(r"\b(cher|chères|plus cher|le plus cher|moins cher|le moins cher)\b", t):
        criteres["question_speciale"] = "prix_extreme"

    return criteres
