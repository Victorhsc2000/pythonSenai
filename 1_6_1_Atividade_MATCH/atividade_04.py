while True:
    print("\n=== CALCULADORA DE DESCONTOS DA LOJA ===")
    print("1 - Informática (10% de desconto)")
    print("2 - Eletrônicos (5% de desconto)")
    print("3 - Acessórios (2% de desconto)")
    print("4 - Sair do programa")
    
    opcao = input("\nEscolha a categoria do produto (1 a 4): ")
    
    # Opção para sair do loop
    if opcao == "4":
        print("\nSaindo do sistema... Boas vendas!")
        break
        
    # Valida se a opção é válida
    if opcao not in ["1", "2", "3"]:
        print("\n[Erro] Opção inválida! Por favor, escolha um número entre 1 e 4.")
        continue  # Volta para o início do loop
        
    # Solicita o preço do produto e converte para número decimal (float)
    preco_original = float(input("Digite o preço original do produto (R$): "))
    
    # Define o percentual e o nome da categoria com base na escolha
    if opcao == "1":
        desconto = 0.10
        nome_categoria = "Informática"
    elif opcao == "2":
        desconto = 0.05
        nome_categoria = "Eletrônicos"
    elif opcao == "3":
        desconto = 0.02
        nome_categoria = "Acessórios"
        
    # Cálculos
    valor_desconto = preco_original * desconto
    preco_final = preco_original - valor_desconto
    
    # Exibe o resultado formatado (:.2f deixa o preço com 2 casas decimais)
    print(f"\n--- RESUMO DA VENDA ---")
    print(f"Categoria: {nome_categoria}")
    print(f"Preço original: R$ {preco_original:.2f}")
    print(f"Desconto aplicado: R$ {valor_desconto:.2f} ({int(desconto * 100)}%)")
    print(f"Valor final a pagar: R$ {preco_final:.2f}")