def calcular_conta():

    tabela_precos = {
        1: 4.00,  # Cachorro-quente
        2: 4.50,  # X-Salada
        3: 5.00,  # X-Bacon
        4: 2.00,  # Torrada Simples
        5: 1.50   # Refrigerante
    }

    while True:

        print("\nEscolha um dos itens abaixo (ou digite 'sair' para encerrar):")
        print("1 - Cachorro-quente")
        print("2 - X-Salada")
        print("3 - X-Bacon")
        print("4 - Torrada Simples")
        print("5 - Refrigerante")

        codigo_item = input("Digite o código do item (1-5) ou 'sair': ")

        if codigo_item.lower() == 'sair':
            print("Saindo do programa...")
            break

        if not codigo_item.isdigit():
            print("Código inválido! Por favor, insira um número ou 'sair'.")
            continue

        codigo_item = int(codigo_item)

        if codigo_item not in tabela_precos:
            print("Código de item inválido.")
            continue

        quantidade = int(input("Digite a quantidade do item: "))

        valor_total = tabela_precos[codigo_item] * quantidade
        print(f"Valor total a pagar: R$ {valor_total:.2f}")

calcular_conta()