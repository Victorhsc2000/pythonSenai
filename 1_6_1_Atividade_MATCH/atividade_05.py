def exibir_menu():
    print("\n" + "="*40)
    print("      SISTEMA DE SUPORTE TÉCNICO")
    print("="*40)
    print("1 - Computador não liga")
    print("2 - Computador Lento")
    print("3 - Problema de Internet")
    print("4 - Problema de impressão")
    print("0 - Sair")
    print("="*40)

def main():
    while True:
        exibir_menu()
        opcao = input("Digite o número correspondente ao problema: ")
        
        if opcao == '1':
            print("\n--- Diagnóstico: Computador não liga ---")
            print("1. Verifique se o cabo de energia está firmemente conectado à tomada e à fonte.")
            print("2. Teste a tomada com outro aparelho para confirmar se há eletricidade.")
            print("3. Se for um computador desktop, verifique se o interruptor traseiro da fonte está ligado.")
            print("4. Tente pressionar o botão Power por alguns segundos.")
            
        elif opcao == '2':
            print("\n--- Diagnóstico: Computador Lento ---")
            print("1. Abra o Gerenciador de Tarefas (Ctrl + Shift + Esc) para verificar o uso de CPU, Memória e Disco.")
            print("2. Reinicie o computador para encerrar processos em segundo plano travados.")
            print("3. Verifique se há atualizações pendentes do sistema operacional.")
            print("4. Remova arquivos temporários ou programas que não utiliza mais.")
            
        elif opcao == '3':
            print("\n--- Diagnóstico: Problema de Internet ---")
            print("1. Verifique se o cabo de rede está bem conectado ou se o Wi-Fi está ativado.")
            print("2. Desligue o modem/roteador da tomada, aguarde 10 segundos e ligue-o novamente.")
            print("3. Tente acessar diferentes sites para confirmar se o problema é geral ou específico.")
            print("4. Execute a ferramenta de Solução de Problemas de Rede do sistema.")
            
        elif opcao == '4':
            print("\n--- Diagnóstico: Problema de impressão ---")
            print("1. Certifique-se de que a impressora está ligada e com papel e tinta/toner suficientes.")
            print("2. Verifique se há algum atolamento de papel visível.")
            print("3. Confira a fila de impressão no computador para cancelar documentos travados.")
            print("4. Desconecte e reconecte o cabo USB ou verifique a conexão Wi-Fi da impressora.")
            
        elif opcao == '0':
            print("\nEncerrando o sistema de suporte. Até logo!")
            break
        else:
            print("\n[Erro] Opção inválida! Por favor, escolha um número entre 0 e 4.")

if __name__ == "__main__":
    main()
