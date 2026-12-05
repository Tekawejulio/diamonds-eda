import pandas as pd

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

print(len(df[(df["x"] == 0) | (df["y"] == 0) | (df["z"] == 0)]))
print(len(df[(df["y"] > 20 )| (df["z"] > 20)]))
print(df[["x", "y", "z"]].describe())