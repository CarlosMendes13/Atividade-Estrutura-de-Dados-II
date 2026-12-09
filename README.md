# E-commerce Sweet Cake Design — Projeto de Estruturas de Dados

Aplicação em Python que simula o núcleo de um comércio eletrônico de confeitaria:
catálogo, busca por nome, carrinho e fila de pedidos. Pode ser usada pelo **console**
ou por uma **interface gráfica em Flet**; as duas usam exatamente o mesmo núcleo
(a classe `Loja`), então as estruturas de dados são as mesmas em ambos os casos.

## Requisitos
- **Console:** Python 3.8 ou superior. Apenas biblioteca padrão, nada para instalar.
- **Interface gráfica (Flet):** Python 3.10 ou superior e o pacote `flet`.

### Instalando o Flet
Use sempre o pip chamado pelo próprio Python:

    python -m pip install flet

Se `python` não for reconhecido no Windows, use `py -m pip install flet`.
Para conferir a instalação:

    python -m pip show flet

## Como executar

### Console
    python main.py          # menu interativo
    python main.py --demo   # demonstração automática (roteiro da apresentação)
    python tests.py         # 20 testes automáticos

### Interface gráfica (Flet)
    python app_flet.py

A interface tem quatro telas, trocadas pela barra de navegação:

| Tela | Função |
|---|---|
| Catálogo | Lista de produtos, busca por nome (trie) e botão para adicionar ao carrinho |
| Carrinho | Itens, total, remoção item a item e finalização do pedido |
| Pedidos | Fila de pedidos pendentes e botão para atender o próximo |
| AVL | Desenho da árvore, altura e número de rotações |

A interface não contém lógica de estruturas de dados: ela apenas chama os métodos da
classe `Loja` e exibe o resultado. Erros esperados (ID duplicado, estoque insuficiente,
carrinho vazio etc.) aparecem como avisos na tela.

## Estruturas de dados (todas implementadas do zero)
| Arquivo | Estrutura | Papel na aplicação |
|---|---|---|
| `avl.py` | Árvore AVL | Catálogo de produtos, chave = ID. Busca/inserção/remoção O(log n) no pior caso |
| `trie.py` | Trie | Busca por nome com sugestão por prefixo (devolve IDs) |
| `carrinho.py` | Lista encadeada | Carrinho de compras |
| `fila_pedidos.py` | Fila (FIFO) | Pedidos pendentes, atendidos na ordem de chegada |

`loja.py` integra as quatro; `main.py` é o menu de console; `app_flet.py` é a interface
gráfica; `produto.py` e `excecoes.py` são de apoio.

Estruturas nativas do Python (`dict`, `set`, `list`) são usadas apenas como apoio
(por exemplo, filhos de cada nó da trie e listas de resultados), nunca como a estrutura
central de cada funcionalidade.

## Regras de negócio
- O estoque só diminui ao **finalizar o pedido**. Antes disso, o carrinho apenas impede pedir mais do que existe.
- Finalizar é "tudo ou nada": se algum item não tiver mais estoque, nada é baixado e o carrinho é mantido.

## Casos-limite tratados
ID duplicado, produto inexistente, item ausente no carrinho, carrinho vazio, fila vazia,
quantidade inválida, estoque insuficiente, busca sem resultado.

## Solução de problemas
**Erro `Fatal error in launcher: Unable to create process using ...pip.exe` (Windows).**
O executável `pip.exe` aponta para um Python que foi movido ou removido. Não use `pip`
diretamente: use `python -m pip install flet` (ou `py -m pip install flet`).

**`python` não é reconhecido.** Reinstale o Python pelo python.org marcando a opção
"Add python.exe to PATH", ou use o launcher `py`.

**Mais de um Python instalado.** Veja qual está em uso com `where python` e
`python --version`, e use sempre `python -m pip` para instalar no mesmo Python que
executa o programa.

**Erro de nome na interface (`ft.app`, `ft.Icons`, `page.open`).** A API do Flet mudou
entre versões. Confira a versão com `python -m pip show flet` e ajuste conforme a
documentação dela (por exemplo, `ft.run(main)` em versões mais novas no lugar de `ft.app(main)`).

## Fontes e materiais consultados
- Material da disciplina de Estruturas de Dados (UFPA) — AVL, árvores de busca, tries, listas e filas.
- Sedgewick & Wayne, *Algorithms*, 4ª ed. — referência geral de árvores balanceadas e tries.
- Biblioteca padrão do Python: `unicodedata` (remover acentos) e `unittest` (testes).
- Flet (https://flet.dev) — biblioteca usada apenas para a interface gráfica.
