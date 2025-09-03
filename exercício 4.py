#exercício 4
import pandas as pd

# arquivo já aberto no ambiente de execução
caminho_arquivo = "dados_aula4.csv"

df = pd.read_csv(caminho_arquivo)

print("Primeiras 5 linhas:")
print(df.head())

print("\n Informações gerais:")
print(df.info())

print("\n Estatísticas descritivas:")
print(df.describe())