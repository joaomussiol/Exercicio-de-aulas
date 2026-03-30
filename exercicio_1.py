while True:
    try:
        idade = int(input("digite sua idade para ver se pode ler: "))
        if idade < 16:
            print ("Você não pode votar!")
            break
        elif idade == 16 or idade == 17:
            print ("Você pode votar se quiser (opcional)")
            break
        else:
            print ("Você pode votar!")
            break

    except ValueError:
        print("Por favor, digite um número válido.")