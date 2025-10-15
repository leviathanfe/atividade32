# O sistema deve ler a média e a frequência do aluno. Ele será aprovado 
# se tiver média ≥ 7 e frequência ≥ 75%. Caso contrário, estará reprovado.
#  Mostre a situação final.

media = float(input("Digite a média do aluno: "))
frequencia = int(input("Insira a frequência do aluno, em porcentagem: "))

if media >= 7 and frequencia >= 75:
    print(f"Aluno Aprovado! Com Uma Média De {media} E A Frêquencia De {frequencia}.")
else:
    print(f"Aluno Reprovado! Com Uma Média De {media} E A Frêquencia De {frequencia}.")