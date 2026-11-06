try:
    num1 = float(input("Digite o primeiro Número: ").replace(",","."))
except:
    print("Valor inválido para o primeiro número")

try:
    num2 = float(input("Digite o segundo Número: ").replace(",","."))
except:
    print("Valor inválido para o segundo número")

try:
    print("Digite umna das operações a seguir: \n")
    print("Para multiplicação digite *")
    print("Para divisão digite /")
    print("Para adição digite +")
    print("Para subtração digite -")
    operador = str(input("Digite o segundo número: ").replace(",","."))


except:
    print("Operador inválido")

match operador:
    case "*":
     resultado = num1 * num2
     print(num1, operador,num2,"é = ",resultado)

match operador:
    case "/":
     resultado = num1 / num2
     print(num1, operador,num2,"é = ",resultado)

match operador:
    case "+":
     resultado = num1 + num2
     print(num1, operador,num2,"é = ",resultado)

match operador:
    case "-":
     resultado = num1 - num2
     print(num1, operador,num2,"é = ",resultado)

    case _:
        print("Operador inválido")
