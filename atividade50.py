# Leia o nome do aluno e três notas (0–10). Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.

aluno = str(input("Digite o nome do aluno: "))
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))
media = (nota1 + nota2 + nota3)/3

if media >= 7:
    print(f"O aluno(a) {aluno}, foi aprovado com a média de {media:.1f}")
elif media >= 5:
    print(f"O aluno(a) {aluno} ficou de recuperação com a média de {media:.1f}")
else:
    print(f"O aluna(a) {aluno} foi reprovado com a média de {media:.1f}")