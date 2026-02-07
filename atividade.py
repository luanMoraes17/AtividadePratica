# Sistema simples de controle de estoque
# Disciplina: Engenharia de Software
# Aluno: Luan Lima de Moraes - RU 5073009

# Dicionário inicial representando o estoque com produtos e quantidades
estoque = {
    "Caneta": 50,
    "Caderno": 30,
    "Lapis": 100
}

# Lista para armazenar o histórico de movimentações (entradas e saídas)
movimentacoes = []

# responsável (conforme solicitado: nome do funcionário é Luan)
RESPONSAVEL = "Luan"


def mostrar_estoque():
    """Exibe todos os produtos e suas quantidades no estoque."""
    print("\n--- ESTOQUE ATUAL ---")
    # Itera sobre os itens do dicionário (chave e valor)
    for produto, quantidade in estoque.items():
        print(f"{produto}: {quantidade} unidades")


def entrada_produto():
    """Registra a entrada de novas unidades de um produto."""
    # Solicita o nome do produto e remove espaços em branco nas pontas
    produto = input("Digite o nome do produto: ").strip()
    
    # Busca a chave correspondente no dicionário ignorando maiúsculas/minúsculas
    chave = None
    for k in estoque.keys():
        if k.lower() == produto.lower():
            chave = k
            break
            
    # Se encontrou o produto no estoque
    if chave:
        try:
            # Tenta converter a entrada da quantidade para um número inteiro
            quantidade = int(input("Digite a quantidade recebida: "))
            if quantidade < 0:
                print("A quantidade deve ser positiva.")
                return
        except ValueError:
            # Informa erro se a conversão falhar (não for número inteiro)
            print("Quantidade inválida. Use um número inteiro.")
            return

        # Solicita a data da entrada
        data_entrada = input("Digite a data da entrada (ex: 07/02/2026): ").strip()
            
        # Adiciona a quantidade informada ao estoque atual
        estoque[chave] += quantidade
        
        # Registra a movimentação no histórico
        movimento = {
            "tipo": "Entrada",
            "produto": chave,
            "quantidade": quantidade,
            "data": data_entrada,
            "responsavel": RESPONSAVEL
        }
        movimentacoes.append(movimento)
        
        print(f"Entrada registrada com sucesso! (Resp: {RESPONSAVEL}, Data: {data_entrada})")
    else:
        # Informa se o produto não foi encontrado na busca
        print("Produto não cadastrado.")


def saida_produto():
    """Registra a saída (venda/retirada) de unidades de um produto."""
    # Solicita o nome do produto e remove espaços em branco nas pontas
    produto = input("Digite o nome do produto: ").strip()
    
    # Busca a chave correspondente no dicionário ignorando maiúsculas/minúsculas
    chave = None
    for k in estoque.keys():
        if k.lower() == produto.lower():
            chave = k
            break
            
    # Se encontrou o produto no estoque
    if chave:
        try:
            # Tenta converter a entrada da quantidade para um número inteiro
            quantidade = int(input("Digite a quantidade retirada: "))
            if quantidade < 0:
                print("A quantidade deve ser positiva.")
                return
        except ValueError:
            # Informa erro se a conversão falhar
            print("Quantidade inválida. Use um número inteiro.")
            return
            
        # Verifica se há quantidade suficiente no estoque para a retirada
        if quantidade <= estoque[chave]:
            # Solicita a data da saída
            data_saida = input("Digite a data da saída (ex: 07/02/2026): ").strip()
            
            # Subtrai a quantidade do estoque
            estoque[chave] -= quantidade
            
            # Registra a movimentação no histórico
            movimento = {
                "tipo": "Saída",
                "produto": chave,
                "quantidade": quantidade,
                "data": data_saida,
                "responsavel": RESPONSAVEL
            }
            movimentacoes.append(movimento)
            
            print(f"Saída registrada com sucesso! (Resp: {RESPONSAVEL}, Data: {data_saida})")
        else:
            # Informa erro se a quantidade solicitada for maior que a disponível
            print("Erro: quantidade insuficiente em estoque.")
    else:
        print("Produto não cadastrado.")


# Loop principal do programa para manter o menu ativo
while True:
    print("\n--- MENU ---")
    print("1 - Mostrar estoque")
    print("2 - Entrada de produto")
    print("3 - Saída de produto")
    print("4 - Sair")

    # Captura a opção escolhida pelo usuário
    opcao = input("Escolha uma opção: ")

    # Verifica qual opção foi escolhida e executa a função correspondente
    if opcao == "1":
        mostrar_estoque()
    elif opcao == "2":
        entrada_produto()
    elif opcao == "3":
        saida_produto()
    elif opcao == "4":
        print("Encerrando o sistema.")
        break # Encerra o loop e finaliza o programa
    else:
        # Trata opções que não sejam 1, 2, 3 ou 4
        print("Opção inválida.")
