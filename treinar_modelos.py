import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (accuracy_score, precision_score,
                             recall_score, f1_score, confusion_matrix)

SEMENTE = 42  # fixa, para os resultados serem reprodutíveis

df = pd.read_csv("phishing.csv")
X = df.drop(columns=["result"])
y = df["result"]  # 1 = legítimo, -1 = phishing

# 80% treino, 20% teste, mantendo a proporção das classes
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.2, random_state=SEMENTE, stratify=y
)

modelos = {
    "Referência (classe mais comum)": DummyClassifier(strategy="most_frequent"),
    "Regressão logística": LogisticRegression(max_iter=1000),
    "Árvore de decisão": DecisionTreeClassifier(max_depth=8, random_state=SEMENTE),
}

for nome, modelo in modelos.items():
    modelo.fit(X_treino, y_treino)
    previsoes = modelo.predict(X_teste)
    print(f"\n=== {nome} ===")
    print("Exatidão :", round(accuracy_score(y_teste, previsoes), 3))
    # phishing (-1) é a classe que queremos apanhar
    print("Precisão :", round(precision_score(y_teste, previsoes, pos_label=-1, zero_division=0), 3))
    print("Recall   :", round(recall_score(y_teste, previsoes, pos_label=-1), 3))
    print("F1       :", round(f1_score(y_teste, previsoes, pos_label=-1), 3))
    print("Matriz de confusão (linhas = real, colunas = previsto; ordem -1, 1):")
    print(confusion_matrix(y_teste, previsoes, labels=[-1, 1]))

# Que características pesaram mais na árvore
arvore = modelos["Árvore de decisão"]
importancias = pd.Series(arvore.feature_importances_, index=X.columns)
print("\nTop 5 características da árvore:")
print(importancias.sort_values(ascending=False).head(5).round(3))