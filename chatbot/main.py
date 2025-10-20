from nlp import extraire_criteres
from db import chercher_hotels, chambres_disponibles_par_hotel, top_hotels, extreme_prix

def afficher_resultats_hotels(result):
    if not result:
        print(" Aucun hôtel trouvé.")
        return
    print("🏨 Hôtels trouvés :")
    for nomho, ville, typ, prix, libres in result:
        print(f"- {nomho} ({ville}), {typ} : {prix:.2f}€ — {libres} chambres libres")

def main():
    print("Tapez 'quitter' pour fermer.\n")
    while True:
        texte = input("Vous : ")
        if texte.lower() in ["quitter", "exit", "bye"]:
            break
        crit = extraire_criteres(texte)

        # --- Questions spéciales ---
        if crit.get("question_speciale") == "top_hotels":
            data = top_hotels()
            if data:
                print(" Hôtels les plus réservés :")
                for nom, nb in data:
                    print(f"- {nom} : {nb} réservations")
            else:
                print("Aucune réservation trouvée.")
            continue

        if crit.get("question_speciale") == "prix_extreme":
            plus = "plus" in texte.lower() or "cher" in texte.lower()
            typ, prix = extreme_prix(plus_cher=plus)
            if typ:
                print(f" La chambre {'la plus chère' if plus else 'la moins chère'} est '{typ}' à {prix}€")
            else:
                print("Aucune info sur les prix.")
            continue

        # --- Dispo hôtel précis ---
        if crit.get("hotel_name") and crit.get("question_speciale") == "disponibilite":
            data = chambres_disponibles_par_hotel(crit["hotel_name"])
            if data:
                print(" Chambres disponibles :")
                for nomho, ville, typ, libres in data:
                    print(f"- {nomho} ({ville}), {typ} : {libres} chambres libres")
            else:
                print(" Aucune chambre libre trouvée pour cet hôtel.")
            continue

        # --- Recherche normale ---
        data = chercher_hotels(
            ville=crit.get("ville"),
            hotel_name=crit.get("hotel_name"),
            type_chambre=crit.get("type_chambre"),
            prix_min=crit.get("prix_min"),
            prix_max=crit.get("prix_max"),
            date_a=crit.get("date_a"),
            date_depart=crit.get("date_depart"),
            nb_chambres=crit.get("nb_chambres")
        )
        afficher_resultats_hotels(data)

if __name__ == "__main__":
    main()
