# Projet_2
création d'un modèle simple de prédiction de ventes d'un jeu vidéo en fonction de 5 critère qui sont :
- l'année de sortie
- le studio de développement
- l'éditeur
- le genre 
- la platforme 

le jeu de donnee utilisé est Video Game Sales DataSet Dec 2016 sur Kaggle
disponible : https://www.kaggle.com/datasets/dileepsahu/video-games-sale-data-set-dec-2016

la structure du modèle est 
3 fichiers python :
- train.py qui sert a entrainer le modèle de prédiction
- interface.py qui sert a contruire et exécuter l'interface graphique
- test.py qui s'occupe de valider les test pour vérifier que le code fonctionne
1 fichier json :
- metadata.json qui sert a gardée et classée les données de la base de donneé
1 fichier joblib :
- model.joblib qui sert a enregistrer le modèle entrainé pour le réutiliser 

le modèle a été entrainée par Régression linéaire et sa fiabilité est de R² : 0.3679

nous avons utilisée des modules et des librairie dont :
- Pandas
- customtkinter 
- joblib
-  matplotlib
- scikit-learn
- json