import pandas as pd
import customtkinter as ctk
import joblib


class NoEntryError(Exception) :
    pass
class IntError(Exception) :
    pass

modele_charge = joblib.load("model.joblib")

window = ctk.CTk()
window.geometry("1000x700")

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

    label_resultat.configure(
        text=f"Le jeu '{nom_jeu}' devrait vendre environ {prediction:.2f} millions de dollars (US)."
    )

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

