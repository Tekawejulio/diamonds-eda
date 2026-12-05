from statistics import correlation

import pandas as pd

import matplotlib.pyplot as plt

import seaborn as sns
from numpy.ma.core import correlate

pd.set_option("display.max_columns", None)

df = pd.read_csv("data/diamonds.csv")
print(df.shape)
#print(df.head())
#print(df.info())
#print(df.describe())

df = df.drop(columns=["Unnamed: 0"])
print(df.columns)
print(df.shape)

print(df.duplicated().sum())
print(df[df.duplicated()])

print(len(df[df["x"] == 0]))
print(len(df[df["y"] == 0]))
print(len(df[df["z"] == 0]))

print(df[(df["y"] > 20) | (df["z"] > 20)])
print(len(df[(df["y"] > 20) | (df["z"] > 20)]))

print(df[(df["x"] == 0) | (df["y"] == 0) | (df["z"] == 0)])
df = df.drop_duplicates()
print("Apres doublons :", df.shape)

df = df[
    (df["x"] > 0) & (df["y"] > 0) & (df["z"] > 0)
    & (df["y"] < 20) & (df["z"] < 20)
]
print("Apres filtre :", df.shape)

ordre_cut = ["Fair", "Good", "Very Good", "Premium", "Ideal"]
ordre_color = ["J", "I", "H", "G", "F", "E", "D"]
ordre_clarity = ["I1", "SI2", "SI1", "VS2", "VS1", "VVS2", "VVS1", "IF"]

sns.histplot(data=df, x="price", bins=50)
plt.title("Distribution du prix des diamants")
plt.xlabel("Prix (USD)")
plt.ylabel("Nombre de diamants")
plt.savefig("images/distribution_prix.png", dpi=150, bbox_inches="tight")
plt.show()

sns.histplot(data=df, x="carat", bins=50)
plt.title("Distribution du poids des diamants")
plt.xlabel("Poids (carats)")
plt.ylabel("Nombre de diamants")
plt.savefig("images/distribution_carat.png", dpi=150, bbox_inches="tight")
plt.show()

sns.countplot(data=df, x="cut", order=ordre_cut)
plt.title("Nombre de diamants selon la qualité de taille")
plt.xlabel("Taille (cut)")
plt.ylabel("Nombre de diamants")
plt.savefig("images/distribution_cut.png", dpi=150, bbox_inches="tight")
plt.show()

sns.countplot(data=df, x="color", order=ordre_color)
plt.title("Nombre de diamants selon la couleur")
plt.xlabel("Couleur (color)")
plt.ylabel("Nombre de diamants")
plt.savefig("images/distribution_color.png", dpi=150, bbox_inches="tight")
plt.show()

sns.countplot(data=df, x="clarity", order=ordre_clarity)
plt.title("Nombre de diamants selon la pureté")
plt.xlabel("Pureté (clarity)")
plt.ylabel("Nombre de diamants")
plt.savefig("images/distribution_clarity.png", dpi=150, bbox_inches="tight")
plt.show()

print("Prix moyen :", df["price"].mean())
print("Prix médian :", df["price"].median())

sns.scatterplot(data=df, x="carat", y="price", alpha=0.3, s=10)
plt.title("Prix selon le poids du diamant")
plt.xlabel("poids (carats")
plt.ylabel("[prix (USD)")
plt.yscale("log")
plt.savefig("images/prix_carat.png", dpi=150, bbox_inches ="tight")
plt.show()

sns.scatterplot(data=df, x="carat", y="price", alpha=0.3, s=10)
plt.title("prix selon le poids du diamant")
plt.xlabel("Poids (carats)")
plt.ylabel("prix (USD)")
plt.savefig("images/prix_carat_log.png", dpi=150, bbox_inches="tight")
plt.show()

sns.boxplot(data=df, x="cut", y="price", order=ordre_cut)
plt.title("Prix selon la qualite de taille")
plt.xlabel("Taille (cut)")
plt.ylabel("prix (USD)")
plt.savefig("images/prix_cut.png", dpi=150, bbox_inches="tight")
plt.show()

sns.boxplot(data=df, x="color", y="price", order=ordre_color)
plt.title("prix selon la couleur")
plt.xlabel("Couleur (color)")
plt.ylabel("prix (USD)")
plt.savefig("images/prix_color.png", dpi=150, bbox_inches="tight")
plt.show()

sns.boxplot(data=df, x="clarity", y="price", order=ordre_clarity)
plt.title("Prix selon la pureté")
plt.xlabel("Pureté (clarity)")
plt.ylabel("prix (USD)")
plt.savefig("images/prix_clarity.png", dpi=150, bbox_inches="tight")
plt.show()

correlation = df.corr(numeric_only=True)

sns.heatmap(correlation, annot=True, fmt=".2f", cmap="coolwarm")
plt.title("Correlation entre les variables numeriques")
plt.savefig("images/correlation.png", dpi=150, bbox_inches="tight")
plt.show()

print(df.groupby("cut")["carat"].mean().reindex(ordre_cut))
print(df.groupby("cut")["price"].median().reindex(ordre_cut))

df_1carat = df[(df["carat"] >= 0.9) & (df["carat"] <= 1.1)]
print(df_1carat.shape)

sns.boxplot(data=df_1carat, x="cut", y="price", order=ordre_cut)
plt.title("Prix selon la taille, diamants de 0,9 à 1,1 carat")
plt.xlabel("Taille (cut)")
plt.ylabel("Prix (USD)")
plt.savefig("images/prix_cut_1carat.png", dpi=150, bbox_inches="tight")
plt.show()

sns.boxplot(data=df_1carat, x="color", y="price", order=ordre_color)
plt.title("Prix selon la couleur, diamants de 0,9 à 1,1 carat")
plt.xlabel("Couleur (color)")
plt.ylabel("Prix (USD)")
plt.savefig("images/prix_color_1carat.png", dpi=150, bbox_inches="tight")
plt.show()

sns.boxplot(data=df_1carat, x="clarity", y="price", order=ordre_clarity)
plt.title("Prix selon la pureté, diamants de 0,9 à 1,1 carat")
plt.xlabel("Pureté (clarity)")
plt.ylabel("Prix (USD)")
plt.savefig("images/prix_clarity_1carat.png", dpi=150, bbox_inches="tight")
plt.show()