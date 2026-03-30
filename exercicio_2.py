numero = int(input("Digite um número inteiro: "))
contador = 0
soma = 0

while numero != 0:
    soma += numero
    contador += 1
    numero = int(input("Digite outro número inteiro: "))

print (soma)