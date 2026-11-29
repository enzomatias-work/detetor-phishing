# Detetor de phishing

Projeto III - Laboratório de Software para Cibersegurança (CTeSP em Cibersegurança, ISTEC).

Protótipo que treina e compara dois modelos de machine learning para classificar sites como legítimos ou phishing.

## Estado

Protótipo. Treina e compara uma regressão logística e uma árvore de decisão com uma referência simples. Ainda não classifica um URL em texto, porque várias características do dataset precisam de consultar a internet.

## Resultados no conjunto de teste (2211 sites)

| Modelo | Exatidão | Precisão | Recall | F1 |
| --- | --- | --- | --- | --- |
| Referência (classe mais comum) | 0,557 | 0,0 | 0,0 | 0,0 |
| Regressão logística | 0,929 | 0,935 | 0,902 | 0,918 |
| Árvore de decisão | 0,941 | 0,922 | 0,948 | 0,935 |

Precisão, recall e F1 medem a classe phishing. Divisão de 80% treino e 20% teste, estratificada, com semente 42.

## Como executar

Requer Python 3.10 ou superior.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python carregar_dados.py
python treinar_modelos.py
```

- `carregar_dados.py` descarrega o dataset, grava `phishing.csv` e mostra o tamanho, os valores em falta e a distribuição das classes.
- `treinar_modelos.py` treina os três modelos e mostra as métricas.

## Dados

Dataset Phishing Websites, UCI Machine Learning Repository: https://archive.ics.uci.edu/dataset/327/phishing+websites (DOI 10.24432/C51W2X).

Criadores: Rami Mohammad e Lee McCluskey. Licença: Creative Commons Attribution 4.0 International (CC BY 4.0).

## Limitações

- Uma única divisão treino/teste, e a profundidade da árvore não foi ajustada.
- O modelo depende muito de uma característica (`sslfinal_state`).
- Ainda não há validação de entrada nem testes de segurança.