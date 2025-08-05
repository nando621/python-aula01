#nome = "lucas"
#idade = 26
#altura = 1.80

#print("meu nome é", nome, "tenho", idade, "anos e minha altura é", altura, "metros.")

#numero1 = 10
#numero2 = 10
#media = (numero1 + numero2) / 2
#print("A média de", numero1, "e", numero2, "é", media, ".")#


#entrada de dados 
nome=input("digite seu nome:")
idade=input("digite sua idae:")
altura=input("digite sua altura:")
#saida de dados
print("seu nome é",nome)
print("sua idade é",idade)
print("sua altura é",altura)
#verificando o tipo de dados
print("o tipo de dado do nome e",type(nome))
print("o tipo de dado da idade e",type(idade))
print("o tipo de dado da altura e",type(altura))
#convertendo idade e altura para int e flot respectivamente
idade=int(idade)
altura=float(altura)
#saida de dados apos conversão
print("sua idade convertida é",idade)
print("sua altura convertida é",altura)
#verificando o tipo de dados após conversão
print("O tipo de dado da idade apos conversão é",type(idade))
print("O tipo de dado da altura apos conversão é",type(altura))