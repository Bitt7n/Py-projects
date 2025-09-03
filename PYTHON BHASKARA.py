import math

while True:
    a=float(input("Digite o valor de a: "))
    b=float(input("Digite o valor de b: "))
    c=float(input("Digite o valor de c: "))

    if a == 0:
        print("impossível calcular: o valor de 'a' não pode ser zero.")

    else:

        delta=b**2-(4*a*c)

        if delta < 0:

            print("Impossível calcular: delta negativo, raízes imaginárias.")

        else:

            raiz_delta=math.sqrt(delta)
            x1=(-b+raiz_delta)/(2*a)
            x2=(-b-raiz_delta)/(2*a)

            print(f"R1={x1:.5f}")
            print(f"R2={x2:.5f}")
            
    repetir=input("Deseja calcular outra equação? (sim/não): ").strip().lower()
            
    if repetir=='não':
                
        print("Encerrando o programa...")
        break