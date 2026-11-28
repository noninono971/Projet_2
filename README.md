# Projet_2
Création d'un modèle simple de prédiction des ventes d'un jeu vidéo en fonction de 5 critères qui sont :
- l'année de sortie
- le studio de développement
- l'éditeur
- le genre
- la plateforme

Le jeu de données utilisé est Video Game Sales DataSet Dec 2016 sur Kaggle.
Disponible : https://www.kaggle.com/datasets/dileepsahu/video-games-sale-data-set-dec-2016

La structure du projet est :
4 fichiers Python :
- train.py qui sert à entraîner le modèle de prédiction
- interface.py qui sert à construire et exécuter l'interface graphique
- logique.py qui sert à vérifier les saisies et à créer le pipeline utilisé pour entraîner le modèle
- test_projet.py qui contient 8 tests pour vérifier les saisies et le fonctionnement du modèle

1 fichier JSON :
- metadata.json qui sert à enregistrer les informations sur les données et le modèle, comme les catégories possibles, les limites des années et le score obtenu

1 fichier joblib :
- model.joblib qui sert à enregistrer le modèle entraîné pour le réutiliser

Le modèle a été entraîné par régression linéaire et son score est de R² : 0.3679. Il explique environ 37 % de la variation des ventes sur les données de test.

Les 8 tests vérifient les saisies correctes, les champs vides, les espaces, les années incorrectes et les prédictions du modèle.

Nous avons utilisé des modules et des bibliothèques dont :
- Pandas
- customtkinter
- joblib
- matplotlib
- scikit-learn
- json
- pytest
