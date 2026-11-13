def inp_str(mensagem):
    while True:
        try:
            texto = str(input(mensagem))
            break

        except:
            print("Carácter inválido!, por favor digite um Caracter Válido")

    return texto


def inp_int(mensagem):
    while True:
        try:
            numero = int(input(mensagem))
            break

        except:
            print("Carácter inválido!, por favor digite um Caracter Válido")

    return numero


def inp_float(mensagem):
    while True:
        try:
            numero = float(input(mensagem).replace(",","."))
            break

        except:
            print("Carácter inválido!, por favor digite um Caracter Válido")

    return numero