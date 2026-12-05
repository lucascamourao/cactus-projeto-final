
ARQUIVO = "catalogo.txt"

# Funções auxiliares 
def separar_campos(linha):
    """Separa os campos sem dividir os caracteres escapados."""
    campos = []
    campo = ""
    escape = False

    for caractere in linha:
        if escape:
            if caractere != ";" and caractere != "\\":
                return None

            campo += caractere
            escape = False

        elif caractere == "\\":
            escape = True

        elif caractere == ";":
            campos.append(campo)
            campo = ""

        else:
            campo += caractere

    if escape:
        return None

    campos.append(campo)

    return campos


def preparar_nome(nome):
    """Prepara o nome para ser armazenado no arquivo."""
    nome = nome.replace("\\", "\\\\")
    nome = nome.replace(";", "\\;")

    return nome


def carregar():
    """Carrega os dados do arquivo para a matriz."""
    colecao = []
    identificadores = []

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            for numero_linha, linha in enumerate(arquivo, start=1):
                dados = separar_campos(linha.rstrip("\n"))

                if dados is None or len(dados) != 3:
                    print(f"Erro: dados inválidos na linha {numero_linha}.")
                    return None

                try:
                    identificador = int(dados[0])
                    nome = dados[1]
                    quantidade = int(dados[2])
                except ValueError:
                    print(f"Erro: dados inválidos na linha {numero_linha}.")
                    return None

                if identificador <= 0 or nome.strip() == "" or quantidade < 0:
                    print(f"Erro: dados inválidos na linha {numero_linha}.")
                    return None

                if identificador in identificadores:
                    print(f"Erro: identificador repetido na linha {numero_linha}.")
                    return None

                colecao.append([identificador, nome, quantidade])
                identificadores.append(identificador)

    except FileNotFoundError:
        print("Arquivo não encontrado. Iniciando coleção vazia.")
        return []

    except (OSError, UnicodeError) as erro:
        print("Não foi possível ler o arquivo:", erro)
        return None

    return colecao


def salvar(colecao):
    """Grava a matriz no arquivo TXT."""
    try:
        with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
            for item in colecao:
                nome = preparar_nome(item[1])

                linha = f"{item[0]};{nome};{item[2]}\n"
                arquivo.write(linha)

        return True

    except OSError as erro:
        print("Não foi possível salvar os dados:", erro)
        return False
    

def cadastrar(colecao):
    """Cadastra um item na matriz."""
    nome = input("Nome do item: ").strip()
    # .strip() remove os espaços em branco do início e do final do texto digitado

    while nome == "":
        print("O nome não pode ficar vazio.")
        nome = input("Nome do item: ").strip()

    quantidade = input("Quantidade: ")

    # outra ideia de validar é filtrar para ser APENAS número positivo
    while not quantidade.isdigit():
        print("Informe uma quantidade inteira não negativa.")
        quantidade = input("Quantidade: ")

    quantidade = int(quantidade)

    identificador = 1

    for item in colecao:
        if item[0] >= identificador:
            identificador = item[0] + 1

    novo_item = [identificador, nome, quantidade]
    colecao.append(novo_item)

    print(f"Item cadastrado com identificador {identificador}.")

    return colecao


def listar(colecao):
    """Lista os itens da matriz."""
    if len(colecao) == 0:
        print("A coleção está vazia.")
    else:
        print("\n===== ITENS CADASTRADOS =====")

        for item in colecao:
            print(
                f"Identificador: {item[0]} | "
                f"Nome: {item[1]} | "
                f"Quantidade: {item[2]}"
            )

    return colecao


def localizar(colecao):
    """Localiza um item pelo identificador."""
    identificador = input("Identificador: ")

    while not identificador.isdigit():
        print("Informe um identificador válido.")
        identificador = input("Identificador: ")

    identificador = int(identificador)

    for item in colecao:
        if item[0] == identificador:
            print(f"Identificador: {item[0]}")
            print(f"Nome: {item[1]}")
            print(f"Quantidade: {item[2]}")
            return colecao

    print("Item não encontrado.")

    return colecao


def alterar(colecao):
    """Altera os dados de um item."""
    identificador = input("Identificador do item: ")

    while not identificador.isdigit():
        print("Informe um identificador válido.")
        identificador = input("Identificador do item: ")

    identificador = int(identificador)

    item_encontrado = False

    for item in colecao:
        if item[0] == identificador:
            item_encontrado = item
            break

    if item_encontrado == False:
        print("Item não encontrado.")
        return colecao

    print("\nO que deseja alterar?")
    print("1 - Nome")
    print("2 - Quantidade")

    opcao = input("Escolha uma opção: ")

    # Dica. Um equivalente é:
    # while opcao not in ("1", "2"):
    while True:
        if opcao == "1" or opcao == "2":
            break 
        print("Inválido! Digite apenas 1 ou 2.")
        opcao = input("Escolha uma opção: ")

    # mudar nome
    if opcao == "1":
        nome = input("Novo nome: ").strip()

        while nome == "":
            print("O nome não pode ficar vazio.")
            nome = input("Novo nome: ").strip()

        item_encontrado[1] = nome

    # mudar quantidade
    if opcao == "2":
        quantidade = input("Nova quantidade: ")

        while not quantidade.isdigit():
            print("Informe uma quantidade inteira não negativa.")
            quantidade = input("Nova quantidade: ")

        item_encontrado[2] = int(quantidade)

    print("Item atualizado com sucesso.")

    return colecao


def mostrar_menu():
    print("\n===== CATÁLOGO DE ITENS =====")
    print("1 - Cadastrar item")
    print("2 - Listar itens")
    print("3 - Localizar item")
    print("4 - Alterar item")
    print("0 - Salvar e sair")


def main():
    # Carrega o arquivo uma única vez, no início.
    colecao = carregar()

    if colecao is None:
        print("Não foi possível iniciar o catálogo.")
        print("O arquivo não será sobrescrito.")
        return

    print(f"{len(colecao)} item(ns) carregado(s).")

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            colecao = cadastrar(colecao)

        elif opcao == "2":
            colecao = listar(colecao)

        elif opcao == "3":
            colecao = localizar(colecao)

        elif opcao == "4":
            colecao = alterar(colecao)

        elif opcao == "0":
            if salvar(colecao):
                print("Dados salvos com sucesso.")
                print("Programa encerrado.")
                break
            else:
                print("Tente salvar novamente.")

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
