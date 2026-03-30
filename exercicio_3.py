while True:
    try:
        numero = int(input("Digite um número inteiro: "))
        for i in range (1, 11):
            print (f"{numero} x {i} = {numero * i}")

        continuar = input ("Deseja continuar? (s/n): ").lower() .strip()
        if continuar == "s":
            continue
        else:
            print ("Programa encerrado.")
            break
    except ValueError:
        print("Por favor, digite um número inteiro válido.")