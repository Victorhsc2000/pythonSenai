import math

def calcular_raio():
    while True:
        try:
            # Solicita o comprimento da circunferência ao usuário
            comprimento = float(input("Digite o comprimento da circunferência (C): "))
            
            if comprimento <= 0:
                print("O comprimento deve ser um valor maior que zero.")
                continue
            
            # Calcula o raio: r = C / (2 * pi)
            raio = comprimento / (2 * math.pi)
            
            print(f"O raio da circunferência é: {raio:.4f}\n")
            
        except ValueError:
            print("Por favor, digite um número válido.")
            continue
        
        # Pergunta se o usuário deseja realizar um novo cálculo ou finalizar
        opcao = input("Deseja realizar um novo cálculo? (s/n): ").strip().lower()
        if opcao != 's':
            print("Encerrando o programa. Até logo!")
            break

if __name__ == "__main__":
    calcular_raio()
 