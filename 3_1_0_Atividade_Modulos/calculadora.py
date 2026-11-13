# main.py - Programa principal
import operacoes
import mod_inputs

def exibir_menu():
    print("\n=== CALCULADORA MODULAR ===")
    print("1. Somar")
    print("2. Subtrair")
    print("3. Multiplicar")
    print("4. Dividir")
    print("0. Sair")

def main():
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == '0':
            print("Encerrando a calculadora. Até logo!")
            break

        if opcao in ('1', '2', '3', '4'):
            try:
                num1 = mod_inputs.inp_float("Digite o primeiro número: ")
                num2 = mod_inputs.inp_float("Digite o segundo número: ")
            except ValueError:
                print("Erro: Digite apenas números válidos!")
                continue

            # Utilizando as funções do módulo importado
            if opcao == '1':
                resultado = operacoes.somar(num1, num2)
            elif opcao == '2':
                resultado = operacoes.subtrair(num1, num2)
            elif opcao == '3':
                resultado = operacoes.multiplicar(num1, num2)
            elif opcao == '4':
                resultado = operacoes.dividir(num1, num2)

            print(f"Resultado: {resultado}")
        else:
            print("Opção inválida! Escolha uma opção entre 0 e 4.")

if __name__ == "__main__":
    main()
