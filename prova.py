numero_secreto = 5 
tentativa = int(input("Adivinhe o número secreto: "))

while tentativa != numero_secreto:
 print("Você errou, tente novamente!")
 tentativa = int(input("Adivinhe o número secreto: "))

print("FIIIM")


numero= int(input("Digite um numero:"))

while numero>=0:
 print(numero)
 numero-=1



 numeros=[2,4,6,8,10]
 nova_lista=[n*3 for n in numeros]
 print(nova_lista)