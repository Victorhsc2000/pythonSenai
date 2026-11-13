from mod_inputs import inp_str

def finalizar():
    while True:
        try:
            opcao = inp_str("\nDeseja Finalizar o programa? Digite S para [SIM] ou N para Executar novamente o programa: ")

            if opcao in ("s", "S") or opcao in ("N","n"):
                break
            else:
                print("Opção inválida!\n")                                         
        except:
            print("Por favor digite uma opção válida")

    if opcao in ("S","s"):
        print("Programa finalizado")
        return False

    else:
        return True