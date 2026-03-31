from tabulate import tabulate

# Função para receber os dados do usuário e salvar eles na agenda
def novoContato():
    nome = input("Coloque o nome do contato: ")
    telefone = input("Coloque o telefone do contato: ")
    email = input("Coloque o email do contato: ")
    twitter = input("Coloque a conta do Twitter do contato: ")
    instagram = input("Coloque a conta do Instagram do contato: ")
    try:
        with open("agenda.txt", "a") as agenda:
            dados = f'{nome},{telefone},{email},{twitter},{instagram}\n'
            agenda.write(dados)
        print("O contato foi cadastrado!")
    except:
        print("Não foi possível salvar o contato!")

# Função para procurar o contato pelo nome
def procurarNome():
    nome = input("Coloque o nome para procurar o contato: ")
    encontrado = False
    try:
        with open("agenda.txt", "r") as agenda:
            for contato in agenda:
                if nome.lower() in contato.split(",")[0].lower():
                    print(contato.strip())
                    encontrado = True
        if not encontrado:
            print("Contato não encontrado!")
    except FileNotFoundError:
        print("Agenda ainda não foi criada!")

# Função para alterar contatos já salvos
def alterarContato():
    nome1 = input("Nome do contato que será alterado: ")
    try:
        with open("agenda.txt", "r") as agenda:
            linhas = agenda.readlines()

        nova_lista = []
        contato_encontrado = False
        for linha in linhas:
            if linha.split(",")[0].lower() != nome1.lower():
                nova_lista.append(linha)
            else:
                contato_encontrado = True

        if not contato_encontrado:
            print("Contato não encontrado!")
            return

        # Receber novos dados
        print("Digite os novos dados do contato:")
        nome = input("Nome: ")
        telefone = input("Telefone: ")
        email = input("Email: ")
        twitter = input("Twitter: ")
        instagram = input("Instagram: ")
        nova_lista.append(f"{nome},{telefone},{email},{twitter},{instagram}\n")

        with open("agenda.txt", "w") as agenda:
            agenda.writelines(nova_lista)

        print("Contato alterado com sucesso!")
    except FileNotFoundError:
        print("Agenda ainda não foi criada!")

# Função para remover contatos já salvos
def removerContato():
    deletar = input("Digite o nome para ser removido: ")
    try:
        with open("agenda.txt", "r") as agenda:
            linhas = agenda.readlines()

        nova_lista = []
        contato_encontrado = False
        for linha in linhas:
            if linha.split(",")[0].lower() != deletar.lower():
                nova_lista.append(linha)
            else:
                contato_encontrado = True

        if not contato_encontrado:
            print("Contato não encontrado!")
            return

        with open("agenda.txt", "w") as agenda:
            agenda.writelines(nova_lista)

        print("O contato foi deletado!")
    except FileNotFoundError:
        print("Agenda ainda não foi criada!")

# Função para gerar os dados de todos os contatos cadastrados
def listaContato():
    try:
        with open("agenda.txt", "r") as agenda:
            linhas = agenda.readlines()
            if not linhas:
                print("Nenhum contato cadastrado!")
                return

            for linha in linhas:
                valores = linha.strip().split(",")
                if len(valores) == 5:
                    table = [
                        ["Nome", valores[0]],
                        ["Telefone", valores[1]],
                        ["Email", valores[2]],
                        ["Twitter", valores[3]],
                        ["Instagram", valores[4]]
                    ]
                    print(tabulate(table))
                    print("-" * 30)
    except FileNotFoundError:
        print("Agenda ainda não foi criada!")

# Função principal da agenda
def main():
    while True:
        escolha = input('''
----------------------------------------
                  MENU

[1] NOVO CONTATO
[2] PROCURAR NOME
[3] ALTERAR CONTATO SALVO
[4] REMOVER CONTATO SALVO
[5] VISUALIZAR CONTATOS SALVOS
[0] SAIR
----------------------------------------
ESCOLHA UMA OPÇÃO: ''')

        if escolha == "1":
            novoContato()
        elif escolha == "2":
            procurarNome()
        elif escolha == "3":
            alterarContato()
        elif escolha == "4":
            removerContato()
        elif escolha == "5":
            listaContato()
        elif escolha == "0":
            print("Saindo da agenda...")
            break
        else:
            print("Opção inválida! Tente novamente.")

# Executa o programa
if __name__ == "__main__":
    main()