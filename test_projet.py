import pytest
import pandas as pd
from logique import verifier_saisie, NoEntryError, IntError, creer_pipeline


def test_saisie_valide():
    annee = verifier_saisie("Mario", "Wii", "2011", "Action", "Nintendo", "Nintendo")
    assert annee == 2011
    assert isinstance(annee, int)


def test_nom_vide():
    with pytest.raises(NoEntryError):
        verifier_saisie("", "Wii", "2011", "Action", "Nintendo", "Nintendo")


def test_annee_vide():
    with pytest.raises(NoEntryError):
        verifier_saisie("Mario", "Wii", "", "Action", "Nintendo", "Nintendo")


def test_developpeur_avec_seulement_espaces():
    with pytest.raises(NoEntryError):
        verifier_saisie("Mario", "Wii", "2011", "Action", "Nintendo", "   ")


def test_annee_avec_lettres():
    with pytest.raises(IntError):
        verifier_saisie("Mario", "Wii", "bonjour", "Action", "Nintendo", "Nintendo")


def test_annee_decimale():
    with pytest.raises(IntError):
        verifier_saisie("Mario", "Wii", "2011.5", "Action", "Nintendo", "Nintendo")


def donnees_simples() -> pd.DataFrame:
    """Retourne cinq jeux pour tester le modèle rapidement."""
    return pd.DataFrame({
        "Platform": ["Wii"] * 5,
        "Genre": ["Action"] * 5,
        "Publisher": ["Nintendo"] * 5,
        "Developer": ["Nintendo"] * 5,
        "Year_of_Release": [2000, 2001, 2002, 2003, 2004]
    })


def test_prediction():
    donnees = donnees_simples()
    modele = creer_pipeline()
    modele.fit(donnees, [1, 1.5, 2, 2.5, 3])
    nouveau = donnees.iloc[[0]].copy()
    nouveau["Year_of_Release"] = 2005
    assert modele.predict(nouveau)[0] == pytest.approx(3.5)


def test_plateforme_inconnue():
    donnees = donnees_simples()
    modele = creer_pipeline()
    modele.fit(donnees, [1, 1.5, 2, 2.5, 3])
    nouveau = donnees.iloc[[0]].copy()
    nouveau["Platform"] = "Console inconnue"
    prediction = modele.predict(nouveau)
    assert len(prediction) == 1
    assert prediction[0] == pytest.approx(1)
