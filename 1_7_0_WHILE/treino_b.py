# Solicita um número ao usuário

try:
    numero = int(input("Digite um número para ver a tabuada: "))

    contador = 1
    print(f"\nTabuada do {numero}:")

    # Utiliza o while para calcular e exibir de 1 a 10
    while contador <= 10:
        resultado = numero * contador
        print(f"{numero} x {contador} = {resultado}")
        contador += 1


except:
 print("Valor digitado inválido")