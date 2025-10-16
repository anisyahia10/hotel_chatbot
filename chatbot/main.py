from nlp import extraire_criteres
from db import chercher_hotels

def run_chatbot():
    print("Bienvenue dans le chatbot de réservation hôtelière !")
    print("Tape 'quitter' pour fermer le programme.\n")

    while True:
        texte = input("Vous : ")
        if "quitter" in texte.lower():
            print("Au revoir !")
            break

        ville, prix_max = extraire_criteres(texte)
        resultats = chercher_hotels(ville, prix_max)

        if not resultats:
            print("Aucun hôtel trouvé.")
        else:
            print("Hôtels trouvés :")
            for h in resultats:
                print(f"Hôtel: {h[1]}, Ville: {h[2]}, Type: {h[3]}, Prix: {h[4]}€")

if __name__ == "__main__":
    run_chatbot()
