import tkinter as tk
from tkinter import scrolledtext
from nlp import extraire_criteres
from db import chercher_hotels, chambres_disponibles_par_hotel, top_hotels, extreme_prix

# --- Fonction pour formater les résultats ---
def afficher_resultats_hotels(result):
    if not result:
        return " Aucun hôtel trouvé.\n"
    s = "🏨 Hôtels trouvés :\n"
    for nomho, ville, typ, prix, libres in result:
        s += f"- {nomho} ({ville}), {typ} : {prix:.2f}€ — {libres} chambres libres\n"
    return s

# --- Logique principale du chatbot ---
def traiter_message(texte):
    crit = extraire_criteres(texte)

    # --- Question spéciale : top hôtels ---
    if crit.get("question_speciale") == "top_hotels":
        data = top_hotels()
        if data:
            s = "🏆 Hôtels les plus réservés :\n"
            for nom, nb in data:
                s += f"- {nom} : {nb} réservations\n"
            return s
        return "Aucune réservation trouvée.\n"

    # --- Question spéciale : prix extrême ---
    if crit.get("prix_min") is not None or crit.get("prix_max") is not None:
        # Filtrer selon ville, hotel, type, prix
        data = chercher_hotels(
            ville=crit.get("ville"),
            hotel_name=crit.get("hotel_name"),
            prix_min=crit.get("prix_min"),
            prix_max=crit.get("prix_max"),
            type_chambre=crit.get("type_chambre"),
        )
        return afficher_resultats_hotels(data)

    # --- Question spéciale : disponibilité d’un hôtel précis ---
    if crit.get("question_speciale") == "disponibilite" or (
        "chambre" in texte.lower() and "libre" in texte.lower() and "hôtel" in texte.lower()
    ):
        nom_hotel = crit.get("hotel_name")
        if not nom_hotel:
            import re
            m = re.search(r"h[oô]tel\s+([\w\-éèêëàâäïîôöûüç' ]+)", texte.lower())
            if m:
                nom_hotel = m.group(1).strip().title()

        if nom_hotel:
            data = chercher_hotels(
                hotel_name=nom_hotel,
                ville=crit.get("ville"),
                prix_min=crit.get("prix_min"),
                prix_max=crit.get("prix_max"),
                type_chambre=crit.get("type_chambre"),
            )
            return afficher_resultats_hotels(data) if data else f"Aucune chambre libre trouvée pour l’hôtel {nom_hotel} avec vos critères.\n"
        else:
            return "Je n’ai pas reconnu le nom de l’hôtel. Pouvez-vous le préciser ?\n"

    # --- Recherche standard ---
    data = chercher_hotels(
        ville=crit.get("ville"),
        hotel_name=crit.get("hotel_name"),
        type_chambre=crit.get("type_chambre"),
        prix_min=crit.get("prix_min"),
        prix_max=crit.get("prix_max"),
        date_a=crit.get("date_a"),
        date_depart=crit.get("date_depart"),
        nb_chambres=crit.get("nb_chambres"),
    )
    return afficher_resultats_hotels(data)

# --- Envoi du message ---
def envoyer_message():
    user_text = entry.get()
    if not user_text.strip():
        return

    chat_area.config(state="normal")
    chat_area.insert(tk.END, f"🧑 Vous : {user_text}\n", "user")
    chat_area.see(tk.END)
    entry.delete(0, tk.END)

    bot_response = traiter_message(user_text)
    chat_area.insert(tk.END, f"🤖 Bot : {bot_response}\n", "bot")
    chat_area.see(tk.END)
    chat_area.config(state="disabled")

# --- Interface graphique principale ---
root = tk.Tk()
root.title("Assistant Hôtelier 🤖")
root.geometry("700x520")
root.configure(bg="#f3f3f3")

# Zone de discussion
chat_area = scrolledtext.ScrolledText(root, wrap=tk.WORD, state="disabled", font=("Arial", 11), bg="white")
chat_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Zone d’entrée utilisateur
entry_frame = tk.Frame(root, bg="#f3f3f3")
entry_frame.pack(padx=10, pady=5, fill=tk.X)

entry = tk.Entry(entry_frame, font=("Arial", 12))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
entry.bind("<Return>", lambda e: envoyer_message())

send_btn = tk.Button(entry_frame, text="Envoyer", command=envoyer_message, bg="#0078D7", fg="white", font=("Arial", 11))
send_btn.pack(side=tk.RIGHT)

root.mainloop()
