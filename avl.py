"""Catálogo de produtos implementado como árvore AVL (chave = ID do produto).

AVL = árvore binária de busca que se autobalanceia. Em cada nó, a diferença de
altura entre as subárvores esquerda e direita (fator de balanceamento) fica
sempre entre -1 e +1. Quando uma inserção ou remoção quebra essa regra, a
árvore faz rotações. Resultado: altura ~ log2(n), então busca, inserção e
remoção custam O(log n) no PIOR caso (uma ABB comum chegaria a O(n) se os IDs
fossem cadastrados em ordem crescente).
"""
from excecoes import ChaveDuplicadaError, ProdutoNaoEncontradoError


class NoAVL:
    def __init__(self, produto):
        self.produto = produto
        self.esq = None
        self.dir = None
        self.altura = 1  # altura de um nó folha


class CatalogoAVL:
    def __init__(self):
        self.raiz = None
        self.tamanho = 0
        self.rotacoes = 0  # contador, usado só para mostrar na demonstração

    # ---------- auxiliares de altura e balanceamento ----------
    @staticmethod
    def _altura(no):
        return no.altura if no else 0

    def _atualizar_altura(self, no):
        no.altura = 1 + max(self._altura(no.esq), self._altura(no.dir))

    def _fator(self, no):
        """Fator de balanceamento = altura(esq) - altura(dir)."""
        return self._altura(no.esq) - self._altura(no.dir) if no else 0

    def _rot_dir(self, y):
        """Rotação simples à direita (caso esquerda-esquerda).
              y            x
             / \\          / \\
            x   C   ->   A   y
           / \\              / \\
          A   B            B   C
        """
        x = y.esq
        y.esq = x.dir
        x.dir = y
        self._atualizar_altura(y)
        self._atualizar_altura(x)
        self.rotacoes += 1
        return x

    def _rot_esq(self, x):
        """Rotação simples à esquerda (caso direita-direita), espelho da anterior."""
        y = x.dir
        x.dir = y.esq
        y.esq = x
        self._atualizar_altura(x)
        self._atualizar_altura(y)
        self.rotacoes += 1
        return y

    def _balancear(self, no):
        """Atualiza a altura do nó e aplica a rotação necessária, se houver."""
        self._atualizar_altura(no)
        fb = self._fator(no)
        if fb > 1:                               # pesada à esquerda
            if self._fator(no.esq) < 0:          # caso esquerda-direita
                no.esq = self._rot_esq(no.esq)   # rotação dupla
            return self._rot_dir(no)
        if fb < -1:                              # pesada à direita
            if self._fator(no.dir) > 0:          # caso direita-esquerda
                no.dir = self._rot_dir(no.dir)   # rotação dupla
            return self._rot_esq(no)
        return no

    # ---------- inserção ----------
    def inserir(self, produto):
        """Insere um produto. Lança ChaveDuplicadaError se o ID já existir."""
        self.raiz = self._inserir(self.raiz, produto)

    def _inserir(self, no, produto):
        if no is None:
            self.tamanho += 1
            return NoAVL(produto)
        if produto.id < no.produto.id:
            no.esq = self._inserir(no.esq, produto)
        elif produto.id > no.produto.id:
            no.dir = self._inserir(no.dir, produto)
        else:
            raise ChaveDuplicadaError(f"Já existe um produto com o ID {produto.id}.")
        return self._balancear(no)  # reequilibra no caminho de volta da recursão

    # ---------- busca ----------
    def buscar(self, id):
        """Retorna o Produto com esse ID, ou None se não existir. O(log n)."""
        no = self.raiz
        while no is not None:
            if id == no.produto.id:
                return no.produto
            no = no.esq if id < no.produto.id else no.dir
        return None

    # ---------- remoção ----------
    def remover(self, id):
        """Remove o produto. Lança ProdutoNaoEncontradoError se o ID não existir."""
        if self.buscar(id) is None:
            raise ProdutoNaoEncontradoError(f"Produto com ID {id} não encontrado.")
        self.raiz = self._remover(self.raiz, id)
        self.tamanho -= 1

    def _remover(self, no, id):
        if id < no.produto.id:
            no.esq = self._remover(no.esq, id)
        elif id > no.produto.id:
            no.dir = self._remover(no.dir, id)
        else:
            # caso 1 e 2: folha ou um só filho -> o filho (ou None) assume o lugar
            if no.esq is None:
                return no.dir
            if no.dir is None:
                return no.esq
            # caso 3: dois filhos -> troca pelo sucessor em ordem
            # (menor nó da subárvore direita) e remove o sucessor de lá
            sucessor = no.dir
            while sucessor.esq is not None:
                sucessor = sucessor.esq
            no.produto = sucessor.produto
            no.dir = self._remover(no.dir, sucessor.produto.id)
        return self._balancear(no)

    # ---------- percursos e informações ----------
    def listar_em_ordem(self):
        """Percurso em ordem (esq, raiz, dir): devolve produtos ordenados por ID."""
        resultado = []
        self._em_ordem(self.raiz, resultado)
        return resultado

    def _em_ordem(self, no, resultado):
        if no is not None:
            self._em_ordem(no.esq, resultado)
            resultado.append(no.produto)
            self._em_ordem(no.dir, resultado)

    def altura(self):
        return self._altura(self.raiz)

    def esta_vazia(self):
        return self.raiz is None

    def __len__(self):
        return self.tamanho

    def desenhar(self):
        """Desenho textual da árvore (de lado: raiz à esquerda, direita no topo)."""
        linhas = []
        self._desenhar(self.raiz, 0, linhas)
        return "\n".join(linhas) if linhas else "(árvore vazia)"

    def _desenhar(self, no, nivel, linhas):
        if no is None:
            return
        self._desenhar(no.dir, nivel + 1, linhas)
        linhas.append("      " * nivel + f"[{no.produto.id}] {no.produto.nome} (h={no.altura})")
        self._desenhar(no.esq, nivel + 1, linhas)
