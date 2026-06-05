import time 
from datetime import datetime
time.sleep(0.5)
NOME = input ("INSIRA O SEU NOME :")

while not NOME.replace(" ", "").isalpha():
    print ("DIGITE APENAS LETRAS.")
    NOME = input ("INSIRA SUE NOME :")

IDADE = input("INSIRA SUA IDADE : ")

while not IDADE.replace(" ", "").isdigit():
    print ("DIGITE APENAS NUMEROS.")
    IDADE = input ("INSIRA SUA IDADE : " )

IDADE= int(IDADE)
if IDADE <= 18:
    print("Voce é Menor de idade")
elif IDADE <= 60:
    print("Voce é uma pessoa Adulto")
else:
    print("Idoso")

produto = input ("Nome do produto :")
valor = input("Valor do produto ? ")
valor = valor.replace("," , ".")
valor = float(valor)
Quantidade = int (input ("Quantidade ?"))

total = valor * Quantidade

print("\n ======= RESUMO DA COMPRA =======")
print(f"Cliente : {NOME}")
print(f"Produto :{produto}")
print(f"Quantidade : {Quantidade}")
print(f"Valor unitario : R${valor:.2f}")
print (f"{NOME} ,  o valor total da compra é R$ {total:.2f}\n")

time.sleep(3)

while True:
    
    print("\n ====Temos algumas opção no nosso menu====")
    print("1 - Cadastrar mais um produto ?")
    print("2 - Ver o valor total de todos os produtos ?")
    print("3 - Sair ? ")
    
    opcao = input("Qual opção deseja ? ")
    
    if opcao == "1":
        NOME = input("Nome do produto ?")
        valor = float(input("Valor do produto ?"))
        quantidade = int(input("Quantidade ? "))
        
        subtotal = valor * Quantidade
        total += subtotal
        
        print (f"{NOME} ,  o valor total da compra é R$ {subtotal:.2f}\n") 

    elif opcao == "2":
        print (f"\n Total dos produtos cadastrados : R$ {total:.2f} ")
        
    elif opcao == "3":
        print ("Até a proxima.")
        break

    else:
        print ("Opcao invalida! Escolha algumas da opção abaixo")


        






