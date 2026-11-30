"""Classe de dados Produto (não implementa estrutura de dados, só guarda informações)."""


def formatar_preco(valor):
    """Formata 25.0 como 'R$ 25,00'."""
    return f"R$ {valor:.2f}".replace(".", ",")


class Produto:
    def __init__(self, id, nome, categoria, preco, estoque):
        if not isinstance(id, int) or id <= 0:
            raise ValueError("O ID deve ser um inteiro positivo.")
        if not nome or not nome.strip():
            raise ValueError("O nome não pode ser vazio.")
        if preco < 0:
            raise ValueError("O preço não pode ser negativo.")
        if not isinstance(estoque, int) or estoque < 0:
            raise ValueError("O estoque deve ser um inteiro >= 0.")
        self.id = id                    # chave da AVL
        self.nome = nome.strip()        # chave da trie
        self.categoria = categoria
        self.preco = float(preco)
        self.estoque = estoque

    def __str__(self):
        return (f"#{self.id:<3} {self.nome:<22} {self.categoria:<16} "
                f"{formatar_preco(self.preco):>10}  estoque: {self.estoque}")
