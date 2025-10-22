import sqlite3
from datetime import datetime

DB_PATH = "data/hotel.db"

def get_connection():
    return sqlite3.connect(DB_PATH)

def _iso(dt):
    return dt.isoformat() if isinstance(dt, datetime) else dt

def chercher_hotels(ville=None, hotel_name=None, type_chambre=None,
                    prix_min=None, prix_max=None,
                    date_a=None, date_depart=None, nb_chambres=None):
    conn = get_connection()
    c = conn.cursor()

    base_q = """
    SELECT h.NUMHO, h.NOMHO, h.VILLEHO, t.NUMTY, t.NOMTY, t.PRIXTY, ch.NUMCH
    FROM HOTELS h
    JOIN CHAMBRES ch ON ch.NUMHO = h.NUMHO
    JOIN TYPESCHAMBRE t ON ch.NUMTY = t.NUMTY
    WHERE 1=1
    """
    params = []
    if ville:
        base_q += " AND h.VILLEHO LIKE ?"
        params.append(f"%{ville}%")
    if hotel_name:
        base_q += " AND h.NOMHO LIKE ?"
        params.append(f"%{hotel_name}%")
    if type_chambre:
        base_q += " AND t.NOMTY LIKE ?"
        params.append(f"%{type_chambre}%")
    if prix_min is not None:
        base_q += " AND t.PRIXTY >= ?"
        params.append(prix_min)
    if prix_max is not None:
        base_q += " AND t.PRIXTY <= ?"
        params.append(prix_max)

    # Disponibilité sur les dates
    if date_a and date_depart:
        base_q += """
        AND ch.NUMCH NOT IN (
            SELECT NUMCH FROM OCCUPATIONS
            WHERE NOT (DATED <= ? OR DATEA >= ?)
        )
        """
        params.extend([_iso(date_a), _iso(date_depart)])

    c.execute(base_q, params)
    rows = c.fetchall()

    # Comptage chambres libres par hotel/type
    agg = {}
    for numho, nomho, villeh, numty, nomty, prix, numch in rows:
        key = (numho, nomho, villeh, numty, nomty, prix)
        agg.setdefault(key, []).append(numch)

    result = []
    for key, ch_list in agg.items():
        numho, nomho, villeh, numty, nomty, prix = key
        libres = len(ch_list)
        if nb_chambres and libres < nb_chambres:
            continue
        result.append((nomho, villeh, nomty, prix, libres))

    conn.close()
    return result

def chambres_disponibles_par_hotel(hotel_name):
    return chercher_hotels(hotel_name=hotel_name)

def top_hotels(limit=3):
    conn = get_connection()
    c = conn.cursor()
    q = """
    SELECT h.NOMHO, COUNT(r.NUMCL) AS nb_resa
    FROM HOTELS h
    LEFT JOIN RESERVATIONS r ON r.NUMHO = h.NUMHO
    GROUP BY h.NUMHO
    ORDER BY nb_resa DESC
    LIMIT ?
    """
    c.execute(q, (limit,))
    r = c.fetchall()
    conn.close()
    return r

def extreme_prix(plus_cher=True):
    conn = get_connection()
    c = conn.cursor()
    order = "DESC" if plus_cher else "ASC"
    q = f"SELECT NOMTY, PRIXTY FROM TYPESCHAMBRE ORDER BY PRIXTY {order} LIMIT 1"
    c.execute(q)
    row = c.fetchone()
    conn.close()
    return row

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
