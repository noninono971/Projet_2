import pandas as pd
import customtkinter as ctk
import joblib


window = ctk.CTk()
window.geometry('1440x810')
window.resizable(False, False)
window.title('Is that it will sell ?')

nb_ventes = 0

def button():
    entry = Label_entry.get()
    Label_exit.configure(
        text=f"Le jeu {entry} devrait se vendre à {nb_ventes} millions d'exemplaires."
    )

button_1 = ctk.CTkButton(
    window,
    text='Rafraîchir',
    command=button,
    fg_color='#1f6e3c',
    hover_color='#144a28'
)
button_1.place(x=300, y=200)

Label_entry = ctk.CTkEntry(
    window,
    width=800,
    height=80,
    corner_radius=7,
    fg_color="#242424",
    placeholder_text="Nom du jeu"
)
Label_entry.place(x=300, y=100)

Label_exit = ctk.CTkLabel(
    window,
    text="",
    font=("Arial", 20)
)
Label_exit.place(x=300, y=300)

window.mainloop()

modele_charge = joblib.load("model.joblib")

test_prediction = modele_charge.predict(
    pd.DataFrame([{
        "Platform": "Wii",
        "Year_of_Release": 2000,
        "Genre": "Platform",
        "Publisher": "Nintendo",
        "Developer": "Game Freak"
    }])
)

print(
    "Ventes mondiales estimées :",
    round(test_prediction[0], 3),
    "millions"
)