from nlp import extraire_criteres
from db import chercher_hotels

def afficher_hotels(hotels):
    if hotels:
        print("Hôtels trouvés :")
        for h in hotels:
            print(f"Hôtel: {h[0]}, Ville: {h[1]}, Type: {h[2]}, Prix: {h[3]}€")
    else:
        print("Aucun hôtel trouvé.")

def main():
    print("Bienvenue dans le chatbot de réservation hôtelière !")
    print("Tape 'quitter' pour fermer le programme.\n")

    while True:
        texte = input("Vous : ")
        if texte.lower() in ["quitter", "exit"]:
            break

        criteres = extraire_criteres(texte)
        hotels = chercher_hotels(
            ville=criteres["ville"],
            type_chambre=criteres["type_chambre"],
            prix_min=criteres["prix_min"],
            prix_max=criteres["prix_max"],
            nb_chambres=criteres["nb_chambres"]
        )

        afficher_hotels(hotels)

if __name__ == "__main__":
    main()
