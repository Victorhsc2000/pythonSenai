import mod_inputs
import operacoes  # Importa o módulo separado com as regras de cálculo

def exibir_cabecalho():
    print("=" * 45)
    print("        CALCULADORA DE IMC (Índice de Massa Corporal)")
    print("=" * 45)
    print("Dica: Digite 'sair' no campo de peso para encerrar o programa.\n")

def calcular_imc():
    exibir_cabecalho()

    while True:
        entrada_peso = mod_inputs.inp_float("Digite seu peso em kg (ex: 70.5) ou 0 para sair: ")       
        
        # Condição para encerrar o programa
        if entrada_peso == 0:
            print("\nEncerrando o programa. Até logo!")
            break
            
        try:
            peso =   float(entrada_peso)
            altura = mod_inputs.inp_float("Digite sua altura em metros (ex: 1.75): ")
            
            
            # Chamando as funções do módulo separado
            imc = operacoes.calcular(peso, altura)
            classificacao = operacoes.classificar(imc)
            
            # Exibição dos resultados 
            print("\n" + "-" * 45)
            print(f" Resultado do IMC")
            print(f" Seu IMC: {imc:.2f}")
            print(f" Classificação: {classificacao}")
            print("-" * 45 + "\n")
            
        except ValueError:
            print("\n[Erro] Entrada inválida. Por favor, utilize apenas números (ex: 75 para peso e 1.70 para altura).\n")

if __name__ == "__main__":
    calcular_imc()
