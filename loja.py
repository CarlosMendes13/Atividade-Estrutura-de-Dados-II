"""Camada de integração: conecta as quatro estruturas de dados.

    AVL   -> catálogo (busca por ID)
    Trie  -> busca por nome (devolve IDs, que a AVL transforma em produtos)
    Lista -> carrinho
    Fila  -> pedidos pendentes
"""
from avl import CatalogoAVL
from trie import Trie
from carrinho import Carrinho
from fila_pedidos import FilaPedidos
from excecoes import (ProdutoNaoEncontradoError, EstoqueInsuficienteError,
                      CarrinhoVazioError)


class Loja:
    def __init__(self):
        self.catalogo = CatalogoAVL()
        self.indice_nomes = Trie()
        self.carrinho = Carrinho()
        self.pedidos = FilaPedidos()

    # ---------- catálogo ----------
    def cadastrar_produto(self, produto):
        # A AVL vai primeiro: se o ID for duplicado ela lança erro e a trie não é tocada.
        self.catalogo.inserir(produto)
        self.indice_nomes.inserir(produto.nome, produto.id)

    def remover_produto(self, id):
        produto = self.catalogo.buscar(id)
        if produto is None:
            raise ProdutoNaoEncontradoError(f"Produto com ID {id} não encontrado.")
        self.catalogo.remover(id)
        self.indice_nomes.remover(produto.nome, id)

    def buscar_por_id(self, id):
        produto = self.catalogo.buscar(id)
        if produto is None:
            raise ProdutoNaoEncontradoError(f"Produto com ID {id} não encontrado.")
        return produto

    def buscar_por_nome(self, prefixo):
        """Trie acha os IDs pelo prefixo; a AVL devolve cada produto completo."""
        ids = self.indice_nomes.sugerir(prefixo)
        return [self.catalogo.buscar(i) for i in ids]

    # ---------- carrinho ----------
    def adicionar_ao_carrinho(self, id, quantidade):
        """Não altera o estoque; apenas impede pedir mais do que existe."""
        produto = self.buscar_por_id(id)
        if not isinstance(quantidade, int) or quantidade <= 0:
            raise ValueError("A quantidade deve ser um inteiro maior que zero.")
        ja_no_carrinho = self.carrinho.quantidade_do(id)
        if ja_no_carrinho + quantidade > produto.estoque:
            raise EstoqueInsuficienteError(
                f"Estoque insuficiente de '{produto.nome}': disponível {produto.estoque}, "
                f"já no carrinho {ja_no_carrinho}.")
        self.carrinho.adicionar(produto.id, produto.nome, produto.preco, quantidade)

    def remover_do_carrinho(self, id):
        self.carrinho.remover(id)

    # ---------- pedidos ----------
    def finalizar_pedido(self):
        """Transforma o carrinho em pedido e SÓ AGORA diminui o estoque.

        Dois passos para não deixar o sistema pela metade:
          1) valida todos os itens (existem? estoque ainda é suficiente?);
          2) só se tudo estiver ok, baixa o estoque, enfileira e esvazia o carrinho.
        """
        if self.carrinho.esta_vazio():
            raise CarrinhoVazioError("O carrinho está vazio.")
        itens = self.carrinho.itens()

        for produto_id, nome, quantidade, _ in itens:
            produto = self.catalogo.buscar(produto_id)
            if produto is None:
                raise ProdutoNaoEncontradoError(f"'{nome}' não existe mais no catálogo.")
            if produto.estoque < quantidade:
                raise EstoqueInsuficienteError(
                    f"Estoque insuficiente de '{nome}': pedido {quantidade}, "
                    f"disponível {produto.estoque}.")

        for produto_id, _, quantidade, _ in itens:
            self.catalogo.buscar(produto_id).estoque -= quantidade

        pedido = self.pedidos.enfileirar(itens, self.carrinho.calcular_total())
        self.carrinho.esvaziar()
        return pedido

    def atender_proximo_pedido(self):
        return self.pedidos.atender_proximo()
