
codigo_peca1, numero_pecas1, valor_unitario_peca1 = input(
        "Digite o código, número de peças e o valor unitário da peça 1 (separados por espaço): "
    ).split()

numero_pecas1 = int(numero_pecas1)
valor_unitario_peca1 = float(valor_unitario_peca1)

codigo_peca2, numero_pecas2, valor_unitario_peca2 = input(
        "Digite o código, número de peças e o valor unitário da peça 2 (separados por espaço): "
    ).split()

numero_pecas2 = int(numero_pecas2)
valor_unitario_peca2 = float(valor_unitario_peca2)

total_peca1 = numero_pecas1 * valor_unitario_peca1
total_peca2 = numero_pecas2 * valor_unitario_peca2
valor_total = total_peca1 + total_peca2

print(f"O valor total a ser pago é: R$ {valor_total:.2f}")

input()