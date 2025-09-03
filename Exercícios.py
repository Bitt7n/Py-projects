# exercícios compilados
# exercício 1
nome = "Paula"
idade = 22
altura = 1.68
estudante = True

print("Tipo de 'nome':", type(nome))
print("Tipo de 'idade':", type(idade))
print("Tipo de 'altura':", type(altura))
print("Tipo de 'estudante':", type(estudante))

altura_str = str(altura)
print("Altura como string:", altura_str)
print("Tipo de 'altura_str':", type(altura_str))

# exercício 2
media = float(input("Digite a média final do aluno: "))

if media >= 7:
    print("Aprovado")
elif 5 <= media < 7:
    print("Recuperação")
else:
    print("Reprovado")

# exercício 3 utilizando o for
soma = 0
for numero in range(1, 101):
    soma += numero

print("A soma de 1 a 100 é:", soma)

# exercício 3 utilizando o while
soma = 0
contador = 1

while contador <= 100:
    soma += contador
    contador += 1

print("A soma de 1 a 100 (while) é:", soma)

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