nume_usuario = input("digite seu nome completo: ")
nume_pai = input("digite o nome completo do seu pai: ")
nume_mae = input("digite o nome completo da sua mae: ")

if nome_usuario and nome_pai and nome_mae:
    print("\nNome do Usuário:")
    print(nume_usuario)
    print("\nNome dos Pais:")
    print(f"{nume_pai} e {nume_mae}")
else:
    print("Erro: Todos os campos devem ser preenchidos nigga")