"""Dados fictícios para testes e demonstração."""
from produto import Produto

PRODUTOS = [
    (1,  "Fluffy Cake",        "bolos-caseiros", 25.00, 8),
    (2,  "Bolo de Pote",       "bolos-caseiros", 12.00, 20),
    (3,  "Bolo Caseiro",       "bolos-caseiros", 30.00, 5),
    (4,  "Brigadeiro Gourmet", "doces",           3.50, 100),
    (5,  "Brownie",            "doces",           8.00, 30),
    (6,  "Cookie",             "biscoitos",       6.00, 40),
    (7,  "Cupcake",            "bolos-caseiros", 10.00, 25),
    (8,  "Torta de Limão",     "tortas",         45.00, 4),
    (9,  "Cheesecake",         "tortas",         55.00, 3),
    (10, "Pudim",              "sobremesas",     18.00, 12),
]


def carregar_catalogo(loja):
    """Cadastra os produtos com IDs em ORDEM CRESCENTE de propósito: é o pior caso
    para uma ABB comum (viraria uma lista), mas a AVL se mantém equilibrada."""
    for dados in PRODUTOS:
        loja.cadastrar_produto(Produto(*dados))
