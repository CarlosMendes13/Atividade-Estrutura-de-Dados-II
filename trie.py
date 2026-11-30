"""Trie (árvore de prefixos) para busca de produtos pelo nome.

Cada aresta representa um caractere. Todas as palavras com o mesmo prefixo
compartilham o mesmo caminho a partir da raiz, então buscar um prefixo custa
O(tamanho do prefixo), independente de quantos produtos existem.

Cada nome é indexado de duas formas: o nome completo ("bolo de pote") e cada
palavra isolada ("bolo", "de", "pote"). Assim, buscar "cake" encontra "Fluffy Cake".
"""
import unicodedata


def normalizar(texto):
    """Minúsculas e sem acentos: 'Limão' -> 'limao'."""
    decomposto = unicodedata.normalize("NFD", texto.strip().lower())
    return "".join(c for c in decomposto if unicodedata.category(c) != "Mn")


class NoTrie:
    def __init__(self):
        self.filhos = {}   # caractere -> NoTrie
        self.ids = set()   # IDs dos produtos cuja chave termina neste nó


class Trie:
    def __init__(self):
        self.raiz = NoTrie()

    @staticmethod
    def _chaves(nome):
        nome_n = normalizar(nome)
        return {nome_n} | set(nome_n.split())

    # ---------- inserção ----------
    def inserir(self, nome, id):
        if not normalizar(nome):
            raise ValueError("O nome não pode ser vazio.")
        for chave in self._chaves(nome):
            no = self.raiz
            for c in chave:
                if c not in no.filhos:
                    no.filhos[c] = NoTrie()
                no = no.filhos[c]
            no.ids.add(id)

    # ---------- busca ----------
    def _descer(self, texto):
        """Segue o caminho do texto; retorna o nó final ou None se não existir."""
        no = self.raiz
        for c in texto:
            no = no.filhos.get(c)
            if no is None:
                return None
        return no

    def buscar_exato(self, nome):
        no = self._descer(normalizar(nome))
        return sorted(no.ids) if no else []

    def sugerir(self, prefixo, limite=10):
        """IDs dos produtos cujo nome (ou alguma palavra dele) começa com o prefixo."""
        p = normalizar(prefixo)
        if not p:
            return []
        no = self._descer(p)
        if no is None:
            return []
        encontrados = set()
        self._coletar(no, encontrados)
        return sorted(encontrados)[:limite]

    def _coletar(self, no, encontrados):
        """Percorre a subárvore (DFS) juntando todos os IDs."""
        encontrados.update(no.ids)
        for filho in no.filhos.values():
            self._coletar(filho, encontrados)

    # ---------- remoção ----------
    def remover(self, nome, id):
        for chave in self._chaves(nome):
            self._remover(self.raiz, chave, 0, id)

    def _remover(self, no, chave, i, id):
        """Remove o ID e poda nós que ficaram inúteis. Retorna True se o nó pode ser podado."""
        if i == len(chave):
            no.ids.discard(id)
        else:
            filho = no.filhos.get(chave[i])
            if filho is None:
                return False
            if self._remover(filho, chave, i + 1, id):
                del no.filhos[chave[i]]
        return not no.ids and not no.filhos
