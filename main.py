equipe = []

def registrar_colaborador():
    print("\n-- Registro de Colaborador --")
    nome = input("Nome: ").strip()
    while True:
        try:
            salario = float(input("Remuneração: R$ "))
            break
        except ValueError:
            print("Valor inválido! Informe um número.")
    equipe.append({"nome": nome, "salario": salario})
    print(f"Colaborador '{nome}' registrado com sucesso!")

def mostrar_colaboradores():
    print("\n-- Colaboradores Registrados --")
    if not equipe:
        print("Nenhum colaborador registrado.")
        return
    for c in equipe:
        print(f"Nome: {c['nome']} | Remuneração: R$ {c['salario']:.2f}")

def localizar_colaborador():
    if not equipe:
        print("Nenhum colaborador registrado.")
        return
    termo = input("Pesquisar por nome: ").strip().lower()
    encontrados = [c for c in equipe if termo in c["nome"].lower()]
    if encontrados:
        print("\n-- Resultados da Pesquisa --")
        for c in encontrados:
            print(f"Nome: {c['nome']} | Remuneração: R$ {c['salario']:.2f}")
    else:
        print("Nenhum colaborador encontrado.")

def media_remuneracao():
    print("\n-- Remuneração Média --")
    if not equipe:
        print("Nenhum colaborador registrado.")
        return
    media = sum(c["salario"] for c in equipe) / len(equipe)
    print(f"Remuneração Média: R$ {media:.2f}")

# Loop principal
while True:
    print("\n=== Menu ===")
    print("1 - Registrar Colaborador")
    print("2 - Exibir Colaboradores")
    print("3 - Procurar Colaborador")
    print("4 - Calcular Remuneração Média")
    print("5 - Encerrar")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        registrar_colaborador()
    elif opcao == "2":
        mostrar_colaboradores()
    elif opcao == "3":
        localizar_colaborador()
    elif opcao == "4":
        media_remuneracao()
    elif opcao == "5":
        print("Encerrando...")
        break
    else:
        print("Opção inválida, tente novamente.")
