Analyse exploratoire du jeu de données Diamonds

Projet d'analyse exploratoire (EDA) en Python sur environ 54 000 diamants : comment le prix dépend-il du poids, de la taille, de la couleur et de la pureté ?

Objectifs
Comprendre la structure du jeu de données et nettoyer les données.
Visualiser la distribution de chaque variable.
Étudier les relations entre le prix et les autres caractéristiques.
Tirer des conclusions chiffrées, appuyées par des graphiques.
Données

Source : Diamonds sur Kaggle

Colonne	Description
carat	Poids du diamant
cut	Qualité de la taille : Fair, Good, Very Good, Premium, Ideal
color	Couleur, de J (la moins bonne) à D (la meilleure)
clarity	Pureté : I1, SI2, SI1, VS2, VS1, VVS2, VVS1, IF
depth	Profondeur totale, en pourcentage
table	Largeur du dessus du diamant par rapport à sa largeur maximale
price	Prix en dollars américains
x, y, z	Longueur, largeur et profondeur, en mm

Le fichier d'origine contient 53 940 lignes et 11 colonnes, dont une colonne d'index (Unnamed: 0) sans intérêt pour l'analyse.

Nettoyage des données

Aucune valeur manquante n'a été détectée. Les opérations suivantes ont été appliquées :

Opération	Lignes retirées	Détail
Colonne Unnamed: 0 supprimée	-	Simple numéro de ligne, redondant avec l'index de pandas
Doublons	146	Lignes strictement identiques sur toutes les colonnes
Dimensions nulles	19	x, y ou z égal à 0, valeur impossible pour un diamant
Valeurs aberrantes	3	y ou z supérieur à 20 mm (jusqu'à 58,9 mm), incohérent avec le poids

Jeu de données après nettoyage : 53 772 lignes, 10 colonnes (168 lignes retirées).

Résultats
1. Le prix est très asymétrique

La majorité des diamants sont bon marché, et une longue traîne s'étend jusqu'à environ 18 800 $. Le prix moyen (3 931 $) est bien supérieur au prix médian (2 401 $), signe de cette asymétrie à droite.

Distribution du prix

2. Le poids est le facteur dominant

Le poids (carat) est corrélé à 0,92 avec le prix, la plus forte corrélation du jeu de données. La hausse n'est pas linéaire : plus le diamant est lourd, plus chaque carat supplémentaire coûte cher. L'échelle logarithmique rend la relation presque linéaire. carat, x, y et z sont corrélés entre eux à plus de 0,98 : ils mesurent presque la même chose.

Prix selon le poids Prix selon le poids, échelle logarithmique Matrice de corrélation

3. Un paradoxe : la meilleure taille semble la moins chère

Sur l'ensemble des données, les diamants de taille « Ideal » ont le prix médian le plus bas (1 813 $), alors que les « Fair » ont le plus élevé (3 282 $). La raison est le poids : les diamants Ideal sont les plus légers (0,70 carat en moyenne) et les Fair les plus lourds (1,04 carat).

Taille	Poids moyen (carat)	Prix médian (USD)
Fair	1,04	3 282
Good	0,85	3 038
Very Good	0,81	2 647
Premium	0,89	3 178
Ideal	0,70	1 813

L'ordre des prix médians suit exactement l'ordre des poids moyens : c'est le poids, et non la qualité, qui explique ces écarts.

Prix selon la taille Prix selon la couleur Prix selon la pureté

4. À poids comparable, la qualité fait monter le prix

En ne gardant que les diamants de 0,9 à 1,1 carat (10 306 diamants), le paradoxe disparaît :

Pureté : la hausse est nette et régulière de I1 à IF, c'est le critère qui fait le plus varier le prix.
Couleur : le prix monte de J à G, puis se stabilise de G à D.
Taille : la hausse est plus faible, et Premium ne dépasse pas Very Good.

Prix selon la taille, 0,9 à 1,1 carat Prix selon la couleur, 0,9 à 1,1 carat Prix selon la pureté, 0,9 à 1,1 carat

Limites
La plage de 0,9 à 1,1 carat n'est pas un poids strictement identique.
L'analyse est descriptive : elle montre des liens entre variables, sans mesurer l'effet isolé de chacune.
Les prix sont ceux du jeu de données, sans date ni contexte de marché.


Technologies

Python 3.13
pandas
matplotlib
seaborn

Lancer le projet 

git clone https://github.com/Tekawejulio/diamonds-eda.git
cd diamonds-eda
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
python analyse.py

Structure du dépôt

diamonds-eda/
├── data/
│   └── diamonds.csv
├── images/
├── analyse.py
├── requirements.txt
├── .gitignore
└── README.md

Julio Nephyl Tekawe Chendjou -
https://www.linkedin.com/in/tekawe-chendjou-julio-nephyl-165652330?utm_source=share_via&utm_content=profile&utm_medium=member_ios



