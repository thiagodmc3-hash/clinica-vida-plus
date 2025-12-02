# Sistema simples da Clínica Vida+
# Cadastro e estatísticas básicas de pacientes

pacientes = []  # lista que vai guardar todos os pacientes

def cadastrar_paciente():
    print("\n=== CADASTRAR PACIENTE ===")
    nome = input("Nome do paciente: ").strip()
    
    # Tratamento de erro para idade
    while True:
        try:
            idade = int(input("Idade: "))
            break
        except ValueError:
            print("Idade inválida! Digite apenas números.")
    
    telefone = input("Telefone: ")

    paciente = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    }

    pacientes.append(paciente)
    print("Paciente cadastrado com sucesso!\n")


def ver_estatisticas():
    print("\n=== ESTATÍSTICAS ===")

    if len(pacientes) == 0:
        print("Nenhum paciente cadastrado ainda.\n")
        return

    total = len(pacientes)
    idade_media = sum(p["idade"] for p in pacientes) / total
    mais_novo = min(pacientes, key=lambda x: x["idade"])
    mais_velho = max(pacientes, key=lambda x: x["idade"])

    print(f"Total de pacientes: {total}")
    print(f"Idade média: {idade_media:.2f} anos")
    print(f"Paciente mais novo: {mais_novo['nome']} ({mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos)\n")


def buscar_paciente():
    print("\n=== BUSCAR PACIENTE ===")
    nome_busca = input("Nome para buscar: ").strip().lower()

    encontrados = [p for p in pacientes if nome_busca in p["nome"].lower()]

    if len(encontrados) == 0:
        print("Nenhum paciente encontrado.\n")
    else:
        print("Pacientes encontrados:")
        for p in encontrados:
            print(f"- {p['nome']} | {p['idade']} anos | Tel: {p['telefone']}")
        print()


def listar_pacientes():
    print("\n=== LISTA DE PACIENTES ===")

    if len(pacientes) == 0:
        print("Nenhum paciente cadastrado.\n")
        return

    for i, p in enumerate(pacientes, start=1):
        print(f"{i}. {p['nome']} - {p['idade']} anos - Tel: {p['telefone']}")
    print()


# ============================
# MENU PRINCIPAL
# ============================
while True:
    print("=== SISTEMA CLÍNICA VIDA+ ===")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar todos os pacientes")
    print("5. Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_paciente()
    elif opcao == "2":
        ver_estatisticas()
    elif opcao == "3":
        buscar_paciente()
    elif opcao == "4":
        listar_pacientes()
    elif opcao == "5":
        print("Saindo do sistema... Até mais!")
        break
    else:
        print("Opção inválida! Tente novamente.\n")