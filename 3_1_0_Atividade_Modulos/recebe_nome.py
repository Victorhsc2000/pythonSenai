import mod_inputs
import mod_sair

start =  True
while start:
    nome = mod_inputs.inp_str("\nDigite o seu nome: ")
    idade = mod_inputs.inp_int("\nDigite sua idade em anos: ")
    peso = mod_inputs.inp_float("\nDigite seu peso em KG")

    print("\n========================= Dados informados ===============================")
    print("Seu nome é",nome)
    print("Seu Peso é", peso,"Kg")
    print("Você possui ",idade,"anos.")

    start = mod_sair.finalizar()
