import pandas as pd

fichier = pd.read_csv("Video_Games.csv")

parametre = fichier[["Platform","Year_of_Release","Genre","Publisher","Developer"]]
cible = fichier["Global_Sales"]

print("bonjour")