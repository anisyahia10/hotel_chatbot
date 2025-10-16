import sqlite3

DB_PATH = 'data/hotel.db'

def get_connection():
    return sqlite3.connect(DB_PATH)

# Exemple de fonction pour chercher hôtels par ville
def chercher_hotels(ville=None, prix_max=None):
    conn = get_connection()
    c = conn.cursor()

    query = "SELECT h.NUMHO, h.NOMHO, h.VILLEHO, t.NOMTY, t.PRIXTY " \
            "FROM HOTELS h " \
            "JOIN CHAMBRES ch ON ch.NUMHO = h.NUMHO " \
            "JOIN TYPESCHAMBRE t ON t.NUMTY = ch.NUMTY " \
            "WHERE 1=1"
    params = []

    if ville:
        query += " AND h.VILLEHO LIKE ?"
        params.append(ville)
    if prix_max:
        query += " AND t.PRIXTY <= ?"
        params.append(prix_max)

    c.execute(query, params)
    result = c.fetchall()
    conn.close()
    return result
