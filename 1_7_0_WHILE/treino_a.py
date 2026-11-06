senha  = 0

while senha != 1234:
      try:

        senha = int(input("Digite sua senha: "))
      except:
        print("Valor inválido por favor digite apenas números. \n")



print("\nSenha Digitada com Sucesso!")


