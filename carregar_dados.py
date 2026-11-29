from ucimlrepo import fetch_ucirepo
import pandas as pd

# Dataset "Phishing Websites" da UCI (id 327)
dados = fetch_ucirepo(id=327)

X = dados.data.features
y = dados.data.targets

df = pd.concat([X, y], axis=1)
df.to_csv("phishing.csv", index=False)

print("Linhas e colunas:", df.shape)
print("\nPrimeiras colunas:")
print(df.head())
print("\nValores em falta:", df.isna().sum().sum())
print("\nDistribuição das classes:")
print(df[y.columns[0]].value_counts())