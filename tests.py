"""Testes automáticos. Execute com:  python tests.py"""
import unittest

from avl import CatalogoAVL
from trie import Trie
from carrinho import Carrinho
from fila_pedidos import FilaPedidos
from loja import Loja
from produto import Produto
from dados_teste import carregar_catalogo
from excecoes import *


def prod(i, nome="P", estoque=10):
    return Produto(i, f"{nome}{i}", "cat", 10.0, estoque)


def balanceada(no):
    """Confere recursivamente que |fator| <= 1 e que a altura guardada está correta."""
    if no is None:
        return True
    ae = no.esq.altura if no.esq else 0
    ad = no.dir.altura if no.dir else 0
    return abs(ae - ad) <= 1 and no.altura == 1 + max(ae, ad) \
        and balanceada(no.esq) and balanceada(no.dir)


class TesteAVL(unittest.TestCase):
    def test_ordem_crescente_continua_balanceada(self):
        a = CatalogoAVL()
        for i in range(1, 128):
            a.inserir(prod(i))
        self.assertTrue(balanceada(a.raiz))
        self.assertLessEqual(a.altura(), 8)   # ABB comum teria altura 127
        self.assertEqual([p.id for p in a.listar_em_ordem()], list(range(1, 128)))

    def test_rotacoes_duplas(self):
        a = CatalogoAVL()
        for i in (30, 10, 20):        # esquerda-direita
            a.inserir(prod(i))
        self.assertEqual(a.raiz.produto.id, 20)
        b = CatalogoAVL()
        for i in (10, 30, 20):        # direita-esquerda
            b.inserir(prod(i))
        self.assertEqual(b.raiz.produto.id, 20)

    def test_duplicado_e_inexistente(self):
        a = CatalogoAVL()
        a.inserir(prod(1))
        with self.assertRaises(ChaveDuplicadaError):
            a.inserir(prod(1))
        self.assertEqual(len(a), 1)
        self.assertIsNone(a.buscar(99))
        with self.assertRaises(ProdutoNaoEncontradoError):
            a.remover(99)

    def test_remocao_mantem_balanceamento(self):
        a = CatalogoAVL()
        for i in range(1, 64):
            a.inserir(prod(i))
        for i in range(1, 64, 2):      # remove os ímpares (inclui nós com 2 filhos)
            a.remover(i)
            self.assertTrue(balanceada(a.raiz))
        self.assertEqual([p.id for p in a.listar_em_ordem()], list(range(2, 64, 2)))
        self.assertEqual(len(a), 31)

    def test_vazia(self):
        a = CatalogoAVL()
        self.assertTrue(a.esta_vazia())
        self.assertEqual(a.listar_em_ordem(), [])
        self.assertEqual(a.altura(), 0)


class TesteTrie(unittest.TestCase):
    def setUp(self):
        self.t = Trie()
        self.t.inserir("Fluffy Cake", 1)
        self.t.inserir("Bolo de Pote", 2)
        self.t.inserir("Bolo Caseiro", 3)
        self.t.inserir("Torta de Limão", 8)

    def test_prefixo(self):
        self.assertEqual(self.t.sugerir("bol"), [2, 3])

    def test_palavra_do_meio_e_acentos(self):
        self.assertEqual(self.t.sugerir("cake"), [1])
        self.assertEqual(self.t.sugerir("LIMAO"), [8])
        self.assertEqual(self.t.sugerir("limão"), [8])

    def test_sem_resultado_e_vazio(self):
        self.assertEqual(self.t.sugerir("pizza"), [])
        self.assertEqual(self.t.sugerir(""), [])

    def test_remocao(self):
        self.t.remover("Bolo de Pote", 2)
        self.assertEqual(self.t.sugerir("bol"), [3])
        self.assertEqual(self.t.sugerir("pot"), [])


class TesteCarrinho(unittest.TestCase):
    def test_adicionar_somar_remover(self):
        c = Carrinho()
        c.adicionar(1, "A", 10.0, 2)
        c.adicionar(2, "B", 5.0, 1)
        c.adicionar(1, "A", 10.0, 1)           # soma na linha existente
        self.assertEqual(c.tamanho, 2)
        self.assertEqual(c.quantidade_do(1), 3)
        self.assertAlmostEqual(c.calcular_total(), 35.0)
        c.remover(2)                           # remove a cauda
        c.adicionar(3, "C", 1.0, 1)            # cauda deve ter sido atualizada
        self.assertEqual([i[0] for i in c.itens()], [1, 3])
        c.remover(1)                           # remove a cabeça
        self.assertEqual([i[0] for i in c.itens()], [3])

    def test_erros(self):
        c = Carrinho()
        with self.assertRaises(ItemNaoEncontradoError):
            c.remover(1)
        with self.assertRaises(ValueError):
            c.adicionar(1, "A", 1.0, 0)
        self.assertTrue(c.esta_vazio())


class TesteFila(unittest.TestCase):
    def test_fifo(self):
        f = FilaPedidos()
        f.enfileirar([(1, "A", 1, 1.0)], 1.0)
        f.enfileirar([(2, "B", 1, 2.0)], 2.0)
        self.assertEqual(f.atender_proximo().numero, 1)
        self.assertEqual(f.atender_proximo().numero, 2)
        with self.assertRaises(FilaVaziaError):
            f.atender_proximo()
        f.enfileirar([(3, "C", 1, 3.0)], 3.0)   # fila reutilizável após esvaziar
        self.assertEqual(f.ver_proximo().numero, 3)

    def test_pedido_sem_itens(self):
        with self.assertRaises(CarrinhoVazioError):
            FilaPedidos().enfileirar([], 0)


class TesteLoja(unittest.TestCase):
    def setUp(self):
        self.l = Loja()
        carregar_catalogo(self.l)

    def test_estoque_so_baixa_ao_finalizar(self):
        self.l.adicionar_ao_carrinho(1, 3)
        self.assertEqual(self.l.buscar_por_id(1).estoque, 8)   # ainda intacto
        self.l.finalizar_pedido()
        self.assertEqual(self.l.buscar_por_id(1).estoque, 5)
        self.assertTrue(self.l.carrinho.esta_vazio())

    def test_estoque_insuficiente_ao_adicionar(self):
        with self.assertRaises(EstoqueInsuficienteError):
            self.l.adicionar_ao_carrinho(9, 4)      # só há 3
        self.l.adicionar_ao_carrinho(9, 2)
        with self.assertRaises(EstoqueInsuficienteError):
            self.l.adicionar_ao_carrinho(9, 2)      # 2 no carrinho + 2 > 3

    def test_finalizar_e_atomico(self):
        self.l.adicionar_ao_carrinho(1, 2)
        self.l.adicionar_ao_carrinho(9, 3)
        self.l.buscar_por_id(9).estoque = 1          # alguém comprou antes
        with self.assertRaises(EstoqueInsuficienteError):
            self.l.finalizar_pedido()
        self.assertEqual(self.l.buscar_por_id(1).estoque, 8)  # nada foi baixado
        self.assertEqual(self.l.pedidos.tamanho, 0)
        self.assertFalse(self.l.carrinho.esta_vazio())

    def test_carrinho_vazio(self):
        with self.assertRaises(CarrinhoVazioError):
            self.l.finalizar_pedido()

    def test_duplicado_nao_corrompe_trie(self):
        with self.assertRaises(ChaveDuplicadaError):
            self.l.cadastrar_produto(Produto(1, "Zzz Novo", "x", 1.0, 1))
        self.assertEqual(self.l.buscar_por_nome("zzz"), [])

    def test_remover_produto_atualiza_trie(self):
        self.l.remover_produto(10)
        self.assertEqual(self.l.buscar_por_nome("pud"), [])
        with self.assertRaises(ProdutoNaoEncontradoError):
            self.l.buscar_por_id(10)

    def test_buscas(self):
        self.assertEqual([p.id for p in self.l.buscar_por_nome("bol")], [2, 3])
        self.assertEqual(self.l.buscar_por_nome("cake")[0].nome, "Fluffy Cake")


if __name__ == "__main__":
    unittest.main(verbosity=2)
