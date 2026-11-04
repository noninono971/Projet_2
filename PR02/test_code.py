import customtkinter as ctk
import tkinter as tk  # Pour StringVar

# Initialisation du thème
ctk.set_appearance_mode("System")  # "Light", "Dark", ou "System"
ctk.set_default_color_theme("blue")

# Création de la fenêtre principale
root = ctk.CTk()
root.title("Mise à jour dynamique Label")
root.geometry("400x200")

# Variable de texte partagée entre Entry et Label
variable_label = tk.StringVar(value="(vide)")

# Champ de saisie lié à la variable
entry = ctk.CTkEntry(master=root, placeholder_text="Tapez ici...", textvariable=variable_label, width=200)
entry.pack(pady=10)

# Label lié à la même variable
label = ctk.CTkLabel(master=root, textvariable=variable_label)
label.pack(pady=10)

root.mainloop()


