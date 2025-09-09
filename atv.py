av1=float(input("digite a primeira nota"))
av2=float(input("digite a segunda nota"))

media=(av1+av2)/2
print("sua media é:",media)



nota_1 = float(input("Digite a primeira nota: "))
nota_2 = float(input("Digite a segunda nota: "))

media = (nota_1 + nota_2) / 2

print("Média:", media)

if media < 5:
    print("O aluno está reprovado.")
elif media < 7:
    print("O aluno está em recuperação.")
else:
    print("O aluno está aprovado.")