"""Fila de pedidos pendentes (FIFO) implementada com lista encadeada.

Guardando ponteiros para o início e o fim, tanto enfileirar quanto desenfileirar
são O(1). (Com uma lista do Python, pop(0) seria O(n).)
"""
from excecoes import FilaVaziaError, CarrinhoVazioError


class Pedido:
    def __init__(self, numero, itens, total):
        self.numero = numero
        self.itens = itens      # lista de (produto_id, nome, quantidade, preco_unit)
        self.total = total
        self.status = "pendente"


class NoPedido:
    def __init__(self, pedido):
        self.pedido = pedido
        self.prox = None


class FilaPedidos:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.tamanho = 0
        self._proximo_numero = 1

    def enfileirar(self, itens, total):
        """Cria um pedido e o coloca no fim da fila."""
        if not itens:
            raise CarrinhoVazioError("Não é possível criar um pedido sem itens.")
        pedido = Pedido(self._proximo_numero, list(itens), total)
        self._proximo_numero += 1
        no = NoPedido(pedido)
        if self.fim is None:
            self.inicio = self.fim = no
        else:
            self.fim.prox = no
            self.fim = no
        self.tamanho += 1
        return pedido

    def atender_proximo(self):
        """Remove e retorna o pedido do início (o mais antigo)."""
        if self.inicio is None:
            raise FilaVaziaError("Não há pedidos pendentes.")
        pedido = self.inicio.pedido
        self.inicio = self.inicio.prox
        if self.inicio is None:
            self.fim = None
        self.tamanho -= 1
        pedido.status = "atendido"
        return pedido

    def ver_proximo(self):
        if self.inicio is None:
            raise FilaVaziaError("Não há pedidos pendentes.")
        return self.inicio.pedido

    def listar_pendentes(self):
        resultado = []
        no = self.inicio
        while no is not None:
            resultado.append(no.pedido)
            no = no.prox
        return resultado

    def esta_vazia(self):
        return self.inicio is None
