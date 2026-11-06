try:

    while True:
        print("\n--- MENU INTERATIVO ---")
        print("1. Consultar saldo")
        print("2. Depositar")
        print("3. Sacar")
        print("4. Sair")
        
        # Recebe a escolha do usuário
        opcao = input("Escolha uma opção (1 a 4): ")
        
        # Verifica qual opção foi escolhida
        if opcao == "1":
            print("\nSeu saldo é de R$:1.000,00.")
            
            
        elif opcao == "2":
            print("\n[Sistema] Você selecionou: Consulta.")
            
            
        elif opcao == "3":
            print("\n[Sistema] Você selecionou: Relatório.")
            # Aqui você colocaria o código para gerar relatórios
            
        elif opcao == "4":
            print("\nSaindo do sistema!")
            break  
            
        else:
            print("\n[Erro] Opção inválida! Por favor, digite um número entre 1 e 4.")


except:
 print("Valor digitado inváldo")