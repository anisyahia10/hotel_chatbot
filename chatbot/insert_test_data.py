import sqlite3
from datetime import datetime, timedelta
import random
import os

# Création du dossier data si nécessaire
if not os.path.exists("data"):
    os.makedirs("data")

conn = sqlite3.connect("data/hotel.db")
c = conn.cursor()

# --- Réinitialisation des tables ---
tables = ["OCCUPATIONS", "RESERVATIONS", "CHAMBRES", "CLIENTS", "TYPESCHAMBRE", "HOTELS"]
for t in tables:
    c.execute(f"DELETE FROM {t}")

# --- HOTELS ---
hotels = [
    (1, "Hôtel Parisien", "12 Rue de la Paix", "Paris", 5),
    (2, "Hôtel du Rhône", "25 Quai Perrache", "Lyon", 4),
    (3, "Hôtel de la Mer", "5 Promenade des Anglais", "Nice", 4),
    (4, "Hôtel Provence", "8 Rue du Soleil", "Marseille", 3),
    (5, "Hôtel Bordeaux Centre", "3 Rue Sainte-Catherine", "Bordeaux", 4),
    (6, "Hôtel Toulouse Sud", "14 Rue des Capitouls", "Toulouse", 3)
]
c.executemany("INSERT INTO HOTELS VALUES (?, ?, ?, ?, ?)", hotels)

# --- TYPESCHAMBRE ---
types = [
    (1, "Simple", 70.00),
    (2, "Double", 110.00),
    (3, "Suite", 220.00),
    (4, "Luxe", 350.00),
    (5, "Familiale", 180.00)
]
c.executemany("INSERT INTO TYPESCHAMBRE VALUES (?, ?, ?)", types)

# --- CHAMBRES ---
room_id = 100
for h in hotels:
    for t in types:
        for _ in range(3):  # 3 chambres de chaque type par hôtel
            room_id += 1
            c.execute("INSERT INTO CHAMBRES VALUES (?, ?, ?)", (room_id, h[0], t[0]))

# --- CLIENTS ---
clients = [
    (1, "Dupont", "Jean", "10 rue A", "Paris"),
    (2, "Martin", "Claire", "20 rue B", "Lyon"),
    (3, "Durand", "Lucie", "15 rue C", "Nice"),
    (4, "Bernard", "Paul", "30 rue D", "Marseille"),
    (5, "Petit", "Sophie", "8 rue E", "Toulouse"),
    (6, "Robert", "Louis", "4 rue F", "Bordeaux"),
    (7, "Moreau", "Camille", "9 rue G", "Lille"),
    (8, "Laurent", "Julien", "18 rue H", "Paris"),
    (9, "Garcia", "Maria", "7 rue I", "Lyon"),
    (10, "Roux", "Hugo", "22 rue J", "Nice")
]
c.executemany("INSERT INTO CLIENTS VALUES (?, ?, ?, ?, ?)", clients)

# --- RESERVATIONS & OCCUPATIONS ---
start_date = datetime(2025, 10, 15)

for client in clients:
    numcl = client[0]
    numho = random.randint(1, len(hotels))
    numty = random.randint(1, len(types))
    nbjours = random.randint(1, 5)
    nbch = random.randint(1, 2)

    datea = start_date + timedelta(days=random.randint(0, 20))
    dated = datea + timedelta(days=nbjours)

    # Insertion dans RESERVATIONS
    c.execute("""
        INSERT INTO RESERVATIONS (NUMCL, NUMHO, NUMTY, DATEA, NBJOURS, NBCHAMBRES)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (numcl, numho, numty, datea.isoformat(), nbjours, nbch))

    # Insertion dans OCCUPATIONS
    c.execute("SELECT NUMCH FROM CHAMBRES WHERE NUMHO=? AND NUMTY=? LIMIT 1", (numho, numty))
    res = c.fetchone()
    if res:
        numch = res[0]
        c.execute("""
            INSERT INTO OCCUPATIONS (NUMCL, NUMHO, NUMCH, DATEA, DATED)
            VALUES (?, ?, ?, ?, ?)
        """, (numcl, numho, numch, datea.isoformat(), dated.isoformat()))

conn.commit()
conn.close()

print(" Données de test réalistes insérées avec succès !")
