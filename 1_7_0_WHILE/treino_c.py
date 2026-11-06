try:

    while True:
        print("\n--- MENU INTERATIVO ---")
        print("1. Cadastro")
        print("2. Consulta")
        print("3. Relatório")
        print("4. Sair")
        
        # Recebe a escolha do usuário
        opcao = input("Escolha uma opção (1 a 4): ")
        
        # Verifica qual opção foi escolhida
        if opcao == "1":
            print("\n[Sistema] Você selecionou: Cadastro.")
            
            
        elif opcao == "2":
            print("\n[Sistema] Você selecionou: Consulta.")
            
            
        elif opcao == "3":
            print("\n[Sistema] Você selecionou: Relatório.")
            # Aqui você colocaria o código para gerar relatórios
            
        elif opcao == "4":
            print("\nSaindo do sistema... Até logo!")
            break  
            
        else:
            print("\n[Erro] Opção inválida! Por favor, digite um número entre 1 e 4.")


except:
 print("Valor digitado inváldo")