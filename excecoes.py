"""Exceções próprias do sistema.

Ter exceções com nomes claros deixa o tratamento de erros explícito
(requisito 5 da atividade: estrutura vazia, elemento inexistente, chave duplicada).
"""


class ErroLoja(Exception):
    """Classe-base: o menu captura esta classe para exibir mensagens amigáveis."""


class ChaveDuplicadaError(ErroLoja):
    """Tentativa de inserir um produto com ID que já existe no catálogo."""


class ProdutoNaoEncontradoError(ErroLoja):
    """Produto inexistente no catálogo."""


class ItemNaoEncontradoError(ErroLoja):
    """Item inexistente no carrinho."""


class CarrinhoVazioError(ErroLoja):
    """Tentativa de finalizar pedido com o carrinho vazio."""


class FilaVaziaError(ErroLoja):
    """Tentativa de atender pedido com a fila vazia."""


class EstoqueInsuficienteError(ErroLoja):
    """Quantidade pedida maior que o estoque disponível."""
