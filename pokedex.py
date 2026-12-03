# Funções auxiliares centralizam as validações usadas nas operações.
def ler_texto(mensagem):
    """Solicita um texto obrigatório, removendo espaços nas extremidades."""
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("O campo não pode ficar vazio.")


def ler_inteiro(mensagem, minimo, maximo=None):
    """Repete a leitura até receber um inteiro dentro do intervalo."""
    while True:
        try:
            valor = int(input(mensagem))
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
            continue

        if valor < minimo or (maximo is not None and valor > maximo):
            if maximo is None:
                print(f"Digite um inteiro maior ou igual a {minimo}.")
            else:
                print(f"Digite um inteiro entre {minimo} e {maximo}.")
            continue
        return valor


def encontrar_nome(pokemons, nome):
    """Localiza a chave original sem diferenciar maiúsculas e minúsculas."""
    for cadastrado in pokemons:
        if cadastrado.casefold() == nome.casefold():
            return cadastrado
    return None


def solicitar_pokemon(pokemons):
    """Busca um Pokémon e informa quando o cadastro não existe."""
    nome = ler_texto("Nome do Pokémon: ")
    chave = encontrar_nome(pokemons, nome)
    if chave is None:
        print(f"Pokémon '{nome}' não cadastrado.")
    return chave


# Cada funcionalidade do menu tem sua própria função.
def adicionar_pokemon(pokemons):
    nome = ler_texto("Nome do Pokémon: ")
    if encontrar_nome(pokemons, nome) is not None:
        print(f"Pokémon '{nome}' já cadastrado.")
        return

    tipo = ler_texto("Tipo do Pokémon: ")
    nivel = ler_inteiro("Nível (1 a 100): ", 1, 100)
    pokemons[nome] = {"tipo": tipo, "nivel": nivel, "capturas": 0}
    print(f"{nome} adicionado com sucesso!")


def listar_pokemons(pokemons):
    if not pokemons:
        print("Nenhum Pokémon cadastrado.")
        return

    for nome in sorted(pokemons, key=str.casefold):
        pokemon = pokemons[nome]
        print(f"{nome} - {pokemon['tipo']} - {pokemon['nivel']}")


def remover_pokemon(pokemons):
    nome = solicitar_pokemon(pokemons)
    if nome is None:
        return
    del pokemons[nome]
    # O histórico preserva as capturas feitas antes da remoção.
    print(f"{nome} removido com sucesso!")


def atualizar_nivel(pokemons):
    nome = solicitar_pokemon(pokemons)
    if nome is None:
        return
    nivel = ler_inteiro("Novo nível (1 a 100): ", 1, 100)
    pokemons[nome]["nivel"] = nivel
    print(f"Nível de {nome} atualizado para {nivel}!")


def registrar_captura(pokemons, historico):
    nome = solicitar_pokemon(pokemons)
    if nome is None:
        return
    quantidade = ler_inteiro("Quantidade capturada (inteiro positivo): ", 1)
    pokemons[nome]["capturas"] += quantidade
    historico.append({"nome": nome, "quantidade": quantidade})
    print(
        f"Captura registrada: {nome} - {quantidade}. "
        f"Total de capturas: {pokemons[nome]['capturas']}."
    )


def exibir_historico(historico):
    if not historico:
        print("Nenhuma captura registrada.")
        return

    # A lista mantém a ordem em que as capturas foram registradas.
    for numero, captura in enumerate(historico, start=1):
        print(f"{numero}. {captura['nome']} - {captura['quantidade']}")


def sair():
    print("Pokédex encerrada. Até a próxima!")


def main():
    # O nome é a chave; cada valor reúne tipo, nível e total de capturas.
    pokemons = {}
    historico = []

    # O loop só termina pela opção de saída ou por interrupção do terminal.
    while True:
        print("\n=== Pokédex ===")
        print("1 - Adicionar Pokémon")
        print("2 - Listar Pokémon")
        print("3 - Remover Pokémon")
        print("4 - Atualizar nível")
        print("5 - Registrar captura")
        print("6 - Exibir histórico de capturas")
        print("7 - Sair")

        try:
            opcao = ler_inteiro("Escolha uma opção: ", 1, 7)
            if opcao == 1:
                adicionar_pokemon(pokemons)
            elif opcao == 2:
                listar_pokemons(pokemons)
            elif opcao == 3:
                remover_pokemon(pokemons)
            elif opcao == 4:
                atualizar_nivel(pokemons)
            elif opcao == 5:
                registrar_captura(pokemons, historico)
            elif opcao == 6:
                exibir_historico(historico)
            else:
                sair()
                break
        except (EOFError, KeyboardInterrupt):
            # Ctrl+C ou fim da entrada encerram sem exibir um traceback.
            print()
            sair()
            break


if __name__ == "__main__":
    main()
