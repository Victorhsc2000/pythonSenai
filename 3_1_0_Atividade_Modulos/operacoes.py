def somar (a,b):
    return a + b

def subtrair (a,b):
    return a - b

def multiplicar (a,b):
    return a * b

def dividir (a,b):
    return a / b


                        #Para o programa calculo imc# 
def calcular(peso, altura):
    """Calcula o Índice de Massa Corporal (IMC)."""
    return peso / (altura ** 2)

def classificar(imc):
    """Retorna a classificação do IMC conforme os critérios da OMS."""
    if imc < 18.5:
        return "Magreza (abaixo do peso)"
    elif 18.5 <= imc < 25:
        return "Peso normal (saudável)"
    elif 25 <= imc < 30:
        return "Sobrepeso"
    elif 30 <= imc < 40:
        return "Obesidade"
    else:
        return "Obesidade Grave"
###################################################