from train import cible_test , score , predictions_test

import pandas as pd
import customtkinter as ctk
import joblib
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class NoEntryError(Exception) :
    pass
class IntError(Exception) :
    pass

modele_charge = joblib.load("model.joblib")

window = ctk.CTk()
window.geometry("1000x700")

historique_predictions = []

def prediction():
    if (entry_nom.get().strip() == '') or (entry_platform.get().strip() == '') or  (entry_annee.get().strip() == '') or (entry_genre.get().strip() == '') or  (entry_publisher.get().strip() == '') or (entry_developer.get() == '') :
        label_resultat.configure(
                text=f"un ou plusieurs champ n'ont pas été remplie "
            )
        raise NoEntryError("Vous n'avez pas rentrez de donnée ")
        
    else :
        nom_jeu = entry_nom.get()
        platform = entry_platform.get()
        try : 
            annee = int(entry_annee.get())
        except ValueError :
            label_resultat.configure(
                 text=f"l'année doit etre un nombre entiers "
            )
            raise IntError("l'année doit etre un convertisable en int")
        genre = entry_genre.get()
        publisher = entry_publisher.get()
        developer = entry_developer.get()
    

    donnees = pd.DataFrame([{
        "Platform": platform,
        "Year_of_Release": annee,
        "Genre": genre,
        "Publisher": publisher,
        "Developer": developer
    }])

    prediction = modele_charge.predict(donnees)[0]

    historique_predictions.append(
            f"{nom_jeu} -> {prediction:.2f} millions d'exemplaires"
        )

    label_resultat.configure(
        text=f"Le jeu '{nom_jeu}' devrait vendre environ {prediction:.2f} millions d'exemplaire.")

def afficher_historique():
    fenetre_historique = ctk.CTkToplevel(window)
    fenetre_historique.title("Historique des prédictions")
    fenetre_historique.geometry("700x400")

    titre = ctk.CTkLabel(
        fenetre_historique,
        text="Historique des prédictions",
        font=("Arial", 20, "bold")
    )
    titre.pack(pady=10)

    textbox = ctk.CTkTextbox(
        fenetre_historique,
        width=650,
        height=300
    )
    textbox.pack(padx=10, pady=10, fill="both", expand=True)

    if len(historique_predictions) == 0:
        textbox.insert("0.0", "Aucune prédiction réalisée.")
    else:
        for prediction in historique_predictions:
            textbox.insert("end", prediction + "\n")

    textbox.configure(state="disabled")


def afficher_fiabilite():
    fenetre = ctk.CTkToplevel(window)
    fenetre.title("Analyse du modèle")
    fenetre.geometry("800x600")

    fig, ax = plt.subplots(figsize=(7,5))

    ax.scatter(predictions_test, cible_test, alpha=0.6)

    valeur_max = max(max(predictions_test), max(cible_test))
    ax.plot([0, valeur_max],
            [0, valeur_max],
            color="red")

    ax.set_xlabel("Valeurs réelles")
    ax.set_ylabel("Valeurs prédites")
    ax.set_title(f"R² = {score:.2f}")

    canvas = FigureCanvasTkAgg(fig, fenetre)
    canvas.draw()
    canvas.get_tk_widget().pack(fill="both", expand=True)


# Bouton Historique
btn_historique = ctk.CTkButton(
    window,
    text="Historique",
    command=afficher_historique
)
btn_historique.pack(pady=10)


btn_graphique = ctk.CTkButton(
    window,
    text="Graphique",
    command=afficher_fiabilite
)
btn_graphique.pack(pady=10)



entry_nom = ctk.CTkEntry(window, placeholder_text="Nom du jeu")
entry_nom.pack(pady=15)

entry_platform = ctk.CTkEntry(window, placeholder_text="Plateforme")
entry_platform.pack(pady=15)

entry_annee = ctk.CTkEntry(window, placeholder_text="Année de sortie")
entry_annee.pack(pady=15)

entry_genre = ctk.CTkEntry(window, placeholder_text="Genre")
entry_genre.pack(pady=15)

entry_publisher = ctk.CTkEntry(window, placeholder_text="Publisher")
entry_publisher.pack(pady=15)

entry_developer = ctk.CTkEntry(window, placeholder_text="Developer")
entry_developer.pack(pady=15)

bouton_prediction = ctk.CTkButton(
    window,
    text="Prédire les ventes",
    command=prediction
)
bouton_prediction.pack(pady=20)

label_resultat = ctk.CTkLabel(window, text="",text_color="white", font=("arial", 16))
label_resultat.pack()


window.mainloop()

