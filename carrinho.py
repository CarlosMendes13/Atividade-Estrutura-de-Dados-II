"""Carrinho de compras implementado como lista encadeada simples.

Cada nó é uma linha do carrinho (produto + quantidade). Adicionar no fim e
remover um item específico não exigem deslocar nenhum outro elemento.
"""
from excecoes import ItemNaoEncontradoError


class NoItem:
    def __init__(self, produto_id, nome, preco_unit, quantidade):
        self.produto_id = produto_id
        self.nome = nome
        self.preco_unit = preco_unit   # preço no momento em que foi adicionado
        self.quantidade = quantidade
        self.prox = None


class Carrinho:
    def __init__(self):
        self.cabeca = None
        self.cauda = None  # guardar a cauda torna a inserção no fim O(1)
        self.tamanho = 0   # número de linhas (produtos distintos)

    def _encontrar(self, produto_id):
        no = self.cabeca
        while no is not None:
            if no.produto_id == produto_id:
                return no
            no = no.prox
        return None

    def quantidade_do(self, produto_id):
        no = self._encontrar(produto_id)
        return no.quantidade if no else 0

    def adicionar(self, produto_id, nome, preco_unit, quantidade):
        """Se o produto já está no carrinho, soma a quantidade; senão cria um nó no fim."""
        if not isinstance(quantidade, int) or quantidade <= 0:
            raise ValueError("A quantidade deve ser um inteiro maior que zero.")
        existente = self._encontrar(produto_id)
        if existente is not None:
            existente.quantidade += quantidade
            return
        novo = NoItem(produto_id, nome, preco_unit, quantidade)
        if self.cabeca is None:
            self.cabeca = self.cauda = novo
        else:
            self.cauda.prox = novo
            self.cauda = novo
        self.tamanho += 1

    def remover(self, produto_id):
        """Remove a linha inteira do produto. Lança ItemNaoEncontradoError se não existir."""
        anterior = None
        atual = self.cabeca
        while atual is not None and atual.produto_id != produto_id:
            anterior = atual
            atual = atual.prox
        if atual is None:
            raise ItemNaoEncontradoError(f"O produto {produto_id} não está no carrinho.")
        if anterior is None:
            self.cabeca = atual.prox          # removeu o primeiro
        else:
            anterior.prox = atual.prox        # "pula" o nó removido
        if atual is self.cauda:
            self.cauda = anterior             # removeu o último
        self.tamanho -= 1

    def itens(self):
        """Lista de tuplas (produto_id, nome, quantidade, preco_unit)."""
        resultado = []
        no = self.cabeca
        while no is not None:
            resultado.append((no.produto_id, no.nome, no.quantidade, no.preco_unit))
            no = no.prox
        return resultado

    def calcular_total(self):
        total = 0.0
        no = self.cabeca
        while no is not None:
            total += no.preco_unit * no.quantidade
            no = no.prox
        return total

    def esvaziar(self):
        self.cabeca = self.cauda = None
        self.tamanho = 0

    def esta_vazio(self):
        return self.cabeca is None
