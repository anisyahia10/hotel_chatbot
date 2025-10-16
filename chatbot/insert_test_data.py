import sqlite3
from datetime import datetime

# Connexion à la base
conn = sqlite3.connect('data/hotel.db')
c = conn.cursor()

# HOTELS (NUMHO, NOMHO, VILLEHO)
c.execute("INSERT INTO HOTELS (NUMHO, NOMHO, VILLEHO) VALUES (1, 'Hotel Parisien', 'Paris')")
c.execute("INSERT INTO HOTELS (NUMHO, NOMHO, VILLEHO) VALUES (2, 'Hotel Lyonnais', 'Lyon')")

# TYPESCHAMBRE (NUMTY, NOMTY, PRIXTY)
c.execute("INSERT INTO TYPESCHAMBRE (NUMTY, NOMTY, PRIXTY) VALUES (1, 'Simple', 80.0)")
c.execute("INSERT INTO TYPESCHAMBRE (NUMTY, NOMTY, PRIXTY) VALUES (2, 'Double', 120.0)")

# CHAMBRES (NUMCH, NUMHO, NUMTY)
c.execute("INSERT INTO CHAMBRES (NUMCH, NUMHO, NUMTY) VALUES (101, 1, 1)")
c.execute("INSERT INTO CHAMBRES (NUMCH, NUMHO, NUMTY) VALUES (102, 1, 2)")
c.execute("INSERT INTO CHAMBRES (NUMCH, NUMHO, NUMTY) VALUES (201, 2, 1)")

# CLIENTS (NUMCL, NOMCL, PRENOMCL, RUEADRCL, VILLECL)
c.execute("INSERT INTO CLIENTS (NUMCL, NOMCL, PRENOMCL, RUEADRCL, VILLECL) VALUES (1, 'Dupont', 'Jean', '10 rue A', 'Paris')")
c.execute("INSERT INTO CLIENTS (NUMCL, NOMCL, PRENOMCL, RUEADRCL, VILLECL) VALUES (2, 'Martin', 'Claire', '20 rue B', 'Lyon')")

# OCCUPATIONS (NUMCL, NUMHO, NUMCH, DATEA, DATED)
c.execute("INSERT INTO OCCUPATIONS (NUMCL, NUMHO, NUMCH, DATEA, DATED) VALUES (1, 1, 101, ?, ?)",
          (datetime(2025, 10, 20, 14, 0), datetime(2025, 10, 22, 11, 0)))
c.execute("INSERT INTO OCCUPATIONS (NUMCL, NUMHO, NUMCH, DATEA, DATED) VALUES (2, 2, 201, ?, ?)",
          (datetime(2025, 10, 21, 15, 0), datetime(2025, 10, 23, 11, 0)))

# Sauvegarder et fermer
conn.commit()
conn.close()

print("Données de test insérées !")
