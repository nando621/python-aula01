#numero = int(input("Digite um número: "))

#while numero >= 0:
   # print(numero)
   # numero -= 1

#soma = 0  
#numero = int(input("Digite um número (ou 0 para parar): "))

#while numero != 0:  
   # soma += numero  
  #  numero = int(input("Digite outro número (ou 0 para parar): "))

#print(f"A soma de todos os números digitados é: {soma}")


numero_secreto = 5 
tentativa = int(input("Adivinhe o número secreto: "))

while tentativa != numero_secreto:
    print("Você errou, tente novamente!")
    tentativa = int(input("Adivinhe o número secreto: "))

print(" Parabéns,Você acertou o número secreto!")

#---------------------------------------
numero= int(input("Digite um numero:"))

while numero>=0:
 print(numero)
 numero-=1



 numeros=[2,4,6,8,10]
 nova_lista=[n*3 for n in numeros]
 print(nova_lista)