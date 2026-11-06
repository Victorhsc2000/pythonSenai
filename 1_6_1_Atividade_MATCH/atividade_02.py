try:
    dia = int(input("Digite um número de 1 a 7: "))

    
    if dia >7:
       print("Dia da semana inválido")
    
    elif dia ==1:
     print("Dia 1 é Domingo")

    elif dia ==2:
     print("Dia 2 é Segunda-Feira")
    
    elif dia ==3:
     print("Dia 3 é Terca-Feira")

    elif dia ==4:
     print("Dia 1 é Quarta-Feira")

    elif dia ==5:
     print("Dia 5 é Quinta-Feira")

    elif dia ==6:
     print("Dia 6 é Sexta-Feira")

    elif dia ==7:
     print("Dia 7 é Sábado")



    

except:
    print("Número digitado inválido")