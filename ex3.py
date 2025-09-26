nota1=float(input("Digite a sua primeira nota"))
nota2=float(input("Digite a sua segunda nota"))
nota3=float(input("Digite a sua terceira nota"))
media=(nota1+nota2+nota3)/3
print(f'O aluno ficou com a média {media:.2f} e está', end=" ")
if media>=6:
    print("Aprovado")
else:
    print("Reprovado")