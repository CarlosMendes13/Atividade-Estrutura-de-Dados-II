# E-commerce Sweet Cake Design — Projeto de Estruturas de Dados

Aplicação de console em Python que simula o núcleo de um comércio eletrônico:
catálogo, busca, carrinho e fila de pedidos.

## Como executar
Requer Python 3.8+ (apenas biblioteca padrão, nada para instalar).

    python main.py          # menu interativo
    python main.py --demo   # demonstração automática (roteiro da apresentação)
    python tests.py         # 20 testes automáticos

## Estruturas de dados (todas implementadas do zero)
| Arquivo | Estrutura | Papel na aplicação |
|---|---|---|
| `avl.py` | Árvore AVL | Catálogo de produtos, chave = ID. Busca/inserção/remoção O(log n) no pior caso |
| `trie.py` | Trie | Busca por nome com sugestão por prefixo (devolve IDs) |
| `carrinho.py` | Lista encadeada | Carrinho de compras |
| `fila_pedidos.py` | Fila (FIFO) | Pedidos pendentes, atendidos na ordem de chegada |

`loja.py` integra as quatro; `main.py` é só o menu; `produto.py` e `excecoes.py` são de apoio.

## Regras de negócio
- O estoque só diminui ao **finalizar o pedido**. Antes disso, o carrinho apenas impede pedir mais do que existe.
- Finalizar é "tudo ou nada": se algum item não tiver mais estoque, nada é baixado e o carrinho é mantido.

## Casos-limite tratados
ID duplicado, produto inexistente, item ausente no carrinho, carrinho vazio, fila vazia,
quantidade inválida, estoque insuficiente, busca sem resultado.

## Fontes e materiais consultados
- Material da disciplina de Estruturas de Dados (UFPA) — AVL, árvores de busca, tries, listas e filas.
- Sedgewick & Wayne, *Algorithms*, 4ª ed. — referência geral de árvores balanceadas e tries.
- Biblioteca padrão do Python: `unicodedata` (remover acentos) e `unittest` (testes).
