import sqlite3
from datetime import datetime

DB_PATH = 'data/hotel.db'

def get_connection():
    return sqlite3.connect(DB_PATH)

def chercher_hotels(ville=None, prix_min=None, prix_max=None, type_chambre=None, nb_chambres=None):
    """
    Recherche les hôtels correspondant aux critères.
    """
    conn = get_connection()
    c = conn.cursor()

    query = """
        SELECT h.NOMHO, h.VILLEHO, t.NOMTY, t.PRIXTY
        FROM HOTELS h
        JOIN CHAMBRES ch ON ch.NUMHO = h.NUMHO
        JOIN TYPESCHAMBRE t ON t.NUMTY = ch.NUMTY
        WHERE 1=1
    """
    params = []

    if ville:
        query += " AND h.VILLEHO LIKE ?"
        params.append(ville)
    if type_chambre:
        query += " AND t.NOMTY LIKE ?"
        params.append(type_chambre)
    if prix_min:
        query += " AND t.PRIXTY >= ?"
        params.append(prix_min)
    if prix_max:
        query += " AND t.PRIXTY <= ?"
        params.append(prix_max)
    if nb_chambres:
        # Si tu veux filtrer selon le nombre de chambres disponibles
        query += " GROUP BY h.NOMHO, t.NOMTY HAVING COUNT(ch.NUMCH) >= ?"
        params.append(nb_chambres)

    c.execute(query, params)
    result = c.fetchall()
    conn.close()
    return result
