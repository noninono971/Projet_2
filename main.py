import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Chargement de la base de donnée 
fichier = pd.read_csv("Video_Games.csv")

# Nettoyage de la base des valeurs manquantes en les remplacants 
fichier = fichier.dropna()


# parametre pris en charge 
parametre  = fichier[
    ["Platform",
     "Year_of_Release",
     "Genre",
     "Publisher",
     "Developer"]
]

# Encodage
parametre = pd.get_dummies(parametre, drop_first=True)

# Variable cible
cible  = fichier["Global_Sales"]

# Séparation
parametre_train, parametre_test, cible_train, cible_test = train_test_split(
    parametre,
    cible,
    test_size=0.2,
    random_state=42
)

# Entraînement
model = LinearRegression()

model.fit(parametre_train, cible_train)

# Évaluation
score = model.score(parametre_test, cible_test)

print("R² =", score)

nouveau_jeu = pd.DataFrame({
    "Platform": ["WiiU"],
    "Year_of_Release": [2011],
    "Genre": ["Shooter"],
    "Publisher": ["Ubisoft"],
    "Developer": ["Game Freak"]
})

nouveau_jeu = pd.get_dummies(nouveau_jeu)

nouveau_jeu = nouveau_jeu.reindex(
    columns=parametre.columns,
    fill_value=0
)

prediction = model.predict(nouveau_jeu)

print("Ventes estimées :", prediction[0])




