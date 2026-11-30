"""Menu de console do e-commerce Sweet Cake Design.

Uso:
    python main.py          -> menu interativo
    python main.py --demo   -> demonstração automática (roteiro da apresentação)
"""
import sys

from loja import Loja
from produto import Produto, formatar_preco
from excecoes import ErroLoja
from dados_teste import carregar_catalogo

MENU = """
========== SWEET CAKE DESIGN ==========
 1. Listar catálogo
 2. Buscar produto por ID
 3. Buscar produto por nome (prefixo)
 4. Adicionar ao carrinho
 5. Remover item do carrinho
 6. Ver carrinho
 7. Finalizar pedido
 8. Atender próximo pedido
 9. Ver fila de pedidos
10. Cadastrar produto
11. Remover produto do catálogo
12. Ver estrutura da árvore AVL
 0. Sair
"""


def ler_int(mensagem):
    try:
        return int(input(mensagem).strip())
    except ValueError:
        raise ValueError("Digite um número inteiro.")


def ler_float(mensagem):
    try:
        return float(input(mensagem).strip().replace(",", "."))
    except ValueError:
        raise ValueError("Digite um número válido.")


def mostrar_produtos(produtos):
    if not produtos:
        print("Nenhum produto encontrado.")
    for p in produtos:
        print(" ", p)


def mostrar_carrinho(loja):
    itens = loja.carrinho.itens()
    if not itens:
        print("Carrinho vazio.")
        return
    for pid, nome, qtd, preco in itens:
        print(f"  #{pid:<3} {nome:<22} {qtd} x {formatar_preco(preco):>9} = {formatar_preco(qtd * preco):>9}")
    print(f"  TOTAL: {formatar_preco(loja.carrinho.calcular_total())}")


def mostrar_pedido(pedido):
    print(f"  Pedido #{pedido.numero} [{pedido.status}] - total {formatar_preco(pedido.total)}")
    for pid, nome, qtd, preco in pedido.itens:
        print(f"     {qtd} x {nome} ({formatar_preco(preco)})")


def executar(loja, opcao):
    if opcao == 1:
        mostrar_produtos(loja.catalogo.listar_em_ordem())
    elif opcao == 2:
        print(loja.buscar_por_id(ler_int("ID: ")))
    elif opcao == 3:
        mostrar_produtos(loja.buscar_por_nome(input("Nome ou prefixo: ")))
    elif opcao == 4:
        loja.adicionar_ao_carrinho(ler_int("ID do produto: "), ler_int("Quantidade: "))
        print("Item adicionado.")
    elif opcao == 5:
        loja.remover_do_carrinho(ler_int("ID do produto a remover: "))
        print("Item removido do carrinho.")
    elif opcao == 6:
        mostrar_carrinho(loja)
    elif opcao == 7:
        mostrar_pedido(loja.finalizar_pedido())
        print("Pedido enviado para a fila.")
    elif opcao == 8:
        mostrar_pedido(loja.atender_proximo_pedido())
    elif opcao == 9:
        pendentes = loja.pedidos.listar_pendentes()
        if not pendentes:
            print("Nenhum pedido pendente.")
        for pedido in pendentes:
            mostrar_pedido(pedido)
    elif opcao == 10:
        produto = Produto(ler_int("ID: "), input("Nome: "), input("Categoria: "),
                          ler_float("Preço: "), ler_int("Estoque: "))
        loja.cadastrar_produto(produto)
        print("Produto cadastrado.")
    elif opcao == 11:
        loja.remover_produto(ler_int("ID do produto: "))
        print("Produto removido.")
    elif opcao == 12:
        print(f"Produtos: {len(loja.catalogo)} | altura: {loja.catalogo.altura()} | "
              f"rotações realizadas: {loja.catalogo.rotacoes}")
        print(loja.catalogo.desenhar())
    else:
        print("Opção inválida.")


def menu_interativo():
    loja = Loja()
    carregar_catalogo(loja)
    while True:
        print(MENU)
        try:
            opcao = ler_int("Escolha: ")
            if opcao == 0:
                print("Até logo!")
                break
            executar(loja, opcao)
        except (ErroLoja, ValueError) as erro:   # erros esperados: mensagem amigável
            print(f"[ERRO] {erro}")


def demonstracao():
    """Roteiro automático para a apresentação."""
    loja = Loja()

    def passo(titulo, funcao):
        print(f"\n--- {titulo}")
        try:
            funcao()
        except (ErroLoja, ValueError) as erro:
            print(f"  [ERRO TRATADO] {erro}")

    passo("1. Carregando 10 produtos com IDs em ordem crescente", lambda: carregar_catalogo(loja))
    passo("2. Estrutura da AVL (sem rotações seria uma 'escada' de altura 10)",
          lambda: print(f"  altura = {loja.catalogo.altura()} | rotações = {loja.catalogo.rotacoes}\n"
                        + loja.catalogo.desenhar()))
    passo("3. Busca por ID (AVL): produto 8", lambda: print(" ", loja.buscar_por_id(8)))
    passo("4. Busca por prefixo (trie): 'bol'", lambda: mostrar_produtos(loja.buscar_por_nome("bol")))
    passo("5. Busca por palavra (trie): 'cake'", lambda: mostrar_produtos(loja.buscar_por_nome("cake")))
    passo("6. Adicionando ao carrinho: 2 Fluffy Cake, 6 Brigadeiros, 1 Cheesecake", lambda: (
        loja.adicionar_ao_carrinho(1, 2), loja.adicionar_ao_carrinho(4, 6), loja.adicionar_ao_carrinho(9, 1)))
    passo("7. Removendo o Brigadeiro do carrinho", lambda: loja.remover_do_carrinho(4))
    passo("8. Carrinho atual", lambda: mostrar_carrinho(loja))
    passo("9. Finalizando pedido (estoque só baixa agora)", lambda: mostrar_pedido(loja.finalizar_pedido()))
    passo("10. Estoque após o pedido (Fluffy Cake era 8)", lambda: print(" ", loja.buscar_por_id(1)))
    passo("11. Segundo pedido: 1 Pudim", lambda: (
        loja.adicionar_ao_carrinho(10, 1), mostrar_pedido(loja.finalizar_pedido())))
    passo("12. Fila de pedidos pendentes (FIFO)", lambda: [mostrar_pedido(p) for p in loja.pedidos.listar_pendentes()])
    passo("13. Atendendo o próximo (deve ser o #1)", lambda: mostrar_pedido(loja.atender_proximo_pedido()))
    print("\n=== CASOS-LIMITE TRATADOS ===")
    passo("a) ID duplicado", lambda: loja.cadastrar_produto(Produto(1, "Outro", "x", 1.0, 1)))
    passo("b) Produto inexistente", lambda: loja.buscar_por_id(99))
    passo("c) Remover item que não está no carrinho", lambda: loja.remover_do_carrinho(5))
    passo("d) Finalizar com carrinho vazio", lambda: loja.finalizar_pedido())
    passo("e) Quantidade acima do estoque", lambda: loja.adicionar_ao_carrinho(9, 50))
    passo("f) Quantidade inválida (0)", lambda: loja.adicionar_ao_carrinho(2, 0))
    passo("g) Atender com fila vazia", lambda: (loja.atender_proximo_pedido(), loja.atender_proximo_pedido()))
    passo("h) Busca por nome sem resultado", lambda: mostrar_produtos(loja.buscar_por_nome("pizza")))


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demonstracao()
    else:
        menu_interativo()
