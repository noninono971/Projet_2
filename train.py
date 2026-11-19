import json
import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# ==========================
# Chargement des données
# ==========================

fichier = pd.read_csv("Video_Games.csv")

# Suppression des lignes incomplètes
fichier = fichier.dropna()

# ==========================
# Variables utilisées
# ==========================

categorical_columns = [
    "Platform",
    "Genre",
    "Publisher",
    "Developer"
]

numerical_columns = [
    "Year_of_Release"
]

parametre = fichier[
    categorical_columns +
    numerical_columns
]

cible = fichier["Global_Sales"]

# ==========================
# Prétraitement
# ==========================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            OneHotEncoder(
                handle_unknown="ignore"
            ),
            categorical_columns
        )
    ],
    remainder="passthrough"
)

# ==========================
# Pipeline
# ==========================

pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", LinearRegression())
])

# ==========================
# Séparation Train/Test
# ==========================

parametre_train, parametre_test, cible_train, cible_test = train_test_split(
    parametre,
    cible,
    test_size=0.2,
    random_state=42
)

# ==========================
# Entraînement
# ==========================

pipeline.fit(
    parametre_train,
    cible_train
)

# ==========================
# Évaluation
# ==========================

score = pipeline.score(
    parametre_test,
    cible_test
)

print(f"Score R² : {score:.4f}")

# ==========================
# Exemple de prédiction
# ==========================

nouveau_jeu = pd.DataFrame([{
    "Platform": "WiiU",
    "Year_of_Release": 2011,
    "Genre": "Shooter",
    "Publisher": "Ubisoft",
    "Developer": "Game Freak"
}])

prediction = pipeline.predict(nouveau_jeu)

print(
    "Ventes mondiales estimées :",
    round(prediction[0], 3),
    "millions"
)

# ==========================
# Sauvegarde du modèle
# ==========================

joblib.dump(
    pipeline,
    "model.joblib",
    compress=3
)

print("Modèle enregistré dans model.joblib")

# ==========================
# Création des métadonnées
# ==========================

metadata = {
    "target": "Global_Sales",

    "dataset_size": len(fichier),

    "metric": {
        "name": "R2",
        "value": round(float(score), 4)
    },

    "categorical_columns": {
        column: sorted(
            fichier[column]
            .dropna()
            .unique()
            .tolist()
        )
        for column in categorical_columns
    },

    "numerical_columns": {
        column: {
            "min": int(
                fichier[column].min()
            ),
            "max": int(
                fichier[column].max()
            )
        }
        for column in numerical_columns
    },

    "features": (
        categorical_columns +
        numerical_columns
    )
}

# ==========================
# Sauvegarde JSON
# ==========================

with open(
    "metadata.json",
    "w",
    encoding="utf-8"
) as fichier_json:

    json.dump(
        metadata,
        fichier_json,
        ensure_ascii=False,
        indent=4
    )

print(
    "Métadonnées enregistrées dans metadata.json"
)

modele_charge = joblib.load("model.joblib")

test_prediction = modele_charge.predict(
    pd.DataFrame([{
        "Platform": "WiiU",
        "Year_of_Release": 2011,
        "Genre": "Shooter",
        "Publisher": "Ubisoft",
        "Developer": "Game Freak"
    }])
)

predictions_test = pipeline.predict(parametre_test)

print("Test chargement :", test_prediction[0])