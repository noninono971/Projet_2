from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.linear_model import LinearRegression

class NoEntryError(Exception):
    pass

class IntError(Exception):
    pass

def verifier_saisie(nom: str, plateforme: str, annee: str,
                    genre: str, editeur: str, developpeur: str) -> int:
    """Vérifie les champs et retourne l'année sous forme d'entier."""
    for champ in [nom, plateforme, annee, genre, editeur, developpeur]:
        if champ.strip() == "":
            raise NoEntryError("Tous les champs doivent être remplis.")
    try:
        return int(annee)
    except ValueError:
        raise IntError("L'année doit être un nombre entier.")

def creer_pipeline() -> Pipeline:
    """Crée le traitement des catégories et la régression linéaire."""
    categories = ["Platform", "Genre", "Publisher", "Developer"]
    preprocessor = ColumnTransformer(
        [("categorical", OneHotEncoder(handle_unknown="ignore"), categories)],
        remainder="passthrough"
    )
    return Pipeline([
        ("preprocessor", preprocessor),
        ("model", LinearRegression())
    ])
