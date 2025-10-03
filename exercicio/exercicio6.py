print("CALCULADORA DE MEDIA BIMESTRAL")

nota_1 = float(input("Digite a nota da primeira formativa: "))
nota_2 = float(input("Digite a nota da segunda formativa: "))
nota_prova_bimestral = float(input("Digite a nota da prova bimestral: "))

media_formativas = (nota_1 + nota_2) / 2

media_bimestral = (media_formativas * 0.3) + (nota_prova_bimestral * 0.7)
print("\n" + "="*40)
print("RESULTADOS:")
print("="*40)
print(f"Nota da 1ª formativa: {nota_1:.1f}")
print(f"Nota da 2ª formativa: {nota_2:.1f}")
print(f"Média das formativas: {media_formativas:.1f}")
print(f"Nota da prova bimestral: {nota_prova_bimestral:.1f}")
print(f"Média bimestral final: {media_bimestral:.1f}")

#ronaldo