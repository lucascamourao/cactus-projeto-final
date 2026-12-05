
ARQUIVO = "catalogo.txt"


# Funções principais

def carregar():
    """Carrega os dados do arquivo para a matriz."""
    colecao = []

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                # Remove espaços e a quebra de linha das extremidades e separa os dados
                # sempre que encontrar um ponto e vírgula (;).
                dados = linha.strip().split(";")

                identificador = int(dados[0])
                nome = dados[1]
                quantidade = int(dados[2])

                colecao.append([identificador, nome, quantidade])

    except FileNotFoundError:
        print("Arquivo não encontrado. Iniciando coleção vazia.")

    return colecao


def salvar(colecao):
    """Grava a matriz no arquivo TXT."""
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        # Percorre cada item cadastrado na matriz
        for item in colecao:
            # Monta uma linha com o identificador, nome e quantidade,
            # separados por ponto e vírgula.
            linha = f"{item[0]};{item[1]};{item[2]}\n"

            # Escreve a linha no arquivo
            arquivo.write(linha)


def cadastrar(colecao):
    """Cadastra um item na matriz."""
    nome = input("Nome do item: ")
    quantidade = int(input("Quantidade: "))

    # Gera o identificador com base na quantidade de itens cadastrados.
    # O +1 faz com que a numeração comece em 1. Se estiver vazio, 0 + 1, o ID vira 1 pois é o primeiro. 
    identificador = len(colecao) + 1

    novo_item = [identificador, nome, quantidade]
    colecao.append(novo_item)

    print("Item cadastrado com sucesso!")

    return colecao


def listar(colecao):
    """Lista os itens da matriz."""
    for item in colecao:
        print(
            f"ID: {item[0]} | "
            f"Nome: {item[1]} | "
            f"Quantidade: {item[2]}"
        )

    return colecao


def localizar(colecao):
    """Localiza um item pelo identificador."""
    identificador = int(input("Identificador: "))

    for item in colecao:
        if item[0] == identificador:
            print(f"ID: {item[0]}")
            print(f"Nome: {item[1]}")
            print(f"Quantidade: {item[2]}")
            break
    else:
        print("Item não encontrado.")

    return colecao


def alterar(colecao):
    """Altera os dados de um item."""
    identificador = int(input("Identificador do item: "))

    for item in colecao:
        if item[0] == identificador:
            print("1 - Alterar nome")
            print("2 - Alterar quantidade")

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                item[1] = input("Novo nome: ")

            elif opcao == "2":
                item[2] = int(input("Nova quantidade: "))

            print("Item atualizado!")
            break
    else:
        print("Item não encontrado.")

    return colecao


def mostrar_menu():
    print("\n===== CATÁLOGO DE ITENS =====")
    print("1 - Cadastrar item")
    print("2 - Listar itens")
    print("3 - Localizar item")
    print("4 - Alterar item")
    print("0 - Salvar e sair")


def main():
    colecao = carregar()

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar(colecao)

        elif opcao == "2":
            listar(colecao)

        elif opcao == "3":
            localizar(colecao)

        elif opcao == "4":
            alterar(colecao)

        elif opcao == "0":
            salvar(colecao)
            print("Dados salvos. Programa encerrado!")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
