import flet as ft
from loja import Loja
from produto import formatar_preco
from excecoes import ErroLoja
from dados_teste import carregar_catalogo


def main(page: ft.Page):
    page.title = "Atividade Estrutura de Dados II"
    loja = Loja()
    carregar_catalogo(loja)

    # ---------- utilitários ----------
    def avisar(msg):
        snack = ft.SnackBar(ft.Text(msg))
        try:
            page.show_dialog(snack) 
        except AttributeError:
            page.open(snack)   

    def executar(acao):
        """Roda uma ação da loja; erros esperados viram aviso na tela."""
        try:
            acao()
        except (ErroLoja, ValueError) as erro:
            avisar(f"Erro: {erro}")
        atualizar_tudo()

    # ---------- tela: catálogo ----------
    busca = ft.TextField(label="Buscar por nome (trie)", expand=True,
                         on_change=lambda e: atualizar_catalogo())
    qtd = ft.TextField(label="Qtd", value="1", width=80)
    lista_catalogo = ft.ListView(expand=True)

    def atualizar_catalogo():
        produtos = (loja.buscar_por_nome(busca.value) if busca.value
                    else loja.catalogo.listar_em_ordem())
        lista_catalogo.controls = [
            ft.ListTile(
                title=ft.Text(p.nome),
                subtitle=ft.Text(f"{formatar_preco(p.preco)}  •  estoque {p.estoque}"),
                trailing=ft.IconButton(
                    ft.Icons.ADD_SHOPPING_CART,
                    # pid=p.id é essencial: fixa o ID de CADA botão (veja a nota abaixo)
                    on_click=lambda e, pid=p.id: executar(
                        lambda: loja.adicionar_ao_carrinho(pid, int(qtd.value))),
                ),
            )
            for p in produtos
        ]

    tela_catalogo = ft.Column([ft.Row([busca, qtd]), lista_catalogo], expand=True)

    # ---------- tela: carrinho ----------
    lista_carrinho = ft.ListView(expand=True)
    total = ft.Text(weight=ft.FontWeight.BOLD)

    def atualizar_carrinho():
        lista_carrinho.controls = [
            ft.ListTile(
                title=ft.Text(nome),
                subtitle=ft.Text(f"{q} x {formatar_preco(preco)}"),
                trailing=ft.IconButton(
                    ft.Icons.DELETE,
                    on_click=lambda e, pid=pid: executar(lambda: loja.remover_do_carrinho(pid))),
            )
            for pid, nome, q, preco in loja.carrinho.itens()
        ]
        total.value = f"Total: {formatar_preco(loja.carrinho.calcular_total())}"

    def finalizar(e):
        executar(lambda: (loja.finalizar_pedido(), avisar("Pedido enviado para a fila!")))

    tela_carrinho = ft.Column(
        [lista_carrinho, total, ft.Button("Finalizar pedido", on_click=finalizar)],
        expand=True, visible=False)

    # ---------- tela: pedidos ----------
    lista_pedidos = ft.ListView(expand=True)

    def atualizar_pedidos():
        lista_pedidos.controls = [
            ft.ListTile(title=ft.Text(f"Pedido #{p.numero} - {formatar_preco(p.total)}"),
                        subtitle=ft.Text(", ".join(f"{q}x {n}" for _, n, q, _ in p.itens)))
            for p in loja.pedidos.listar_pendentes()
        ]

    tela_pedidos = ft.Column(
        [lista_pedidos,
         ft.Button("Atender próximo",
                           on_click=lambda e: executar(loja.atender_proximo_pedido))],
        expand=True, visible=False)

    # ---------- tela: árvore AVL ----------
    info_avl = ft.Text()
    desenho_avl = ft.Text(font_family="Courier New", selectable=True)

    def atualizar_avl():
        info_avl.value = (f"Produtos: {len(loja.catalogo)}  |  altura: {loja.catalogo.altura()}"
                          f"  |  rotações: {loja.catalogo.rotacoes}")
        desenho_avl.value = loja.catalogo.desenhar()

    tela_avl = ft.Column([info_avl, ft.Column([desenho_avl], scroll=ft.ScrollMode.AUTO, expand=True)],
                         expand=True, visible=False)

    # ---------- navegação ----------
    telas = [tela_catalogo, tela_carrinho, tela_pedidos, tela_avl]

    def trocar_tela(e):
        for i, tela in enumerate(telas):
            tela.visible = (i == e.control.selected_index)
        page.update()

    page.navigation_bar = ft.NavigationBar(
        on_change=trocar_tela,
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.STOREFRONT, label="Catálogo"),
            ft.NavigationBarDestination(icon=ft.Icons.SHOPPING_CART, label="Carrinho"),
            ft.NavigationBarDestination(icon=ft.Icons.RECEIPT_LONG, label="Pedidos"),
            ft.NavigationBarDestination(icon=ft.Icons.ACCOUNT_TREE, label="AVL"),
        ],
    )

    def atualizar_tudo():
        atualizar_catalogo(); atualizar_carrinho(); atualizar_pedidos(); atualizar_avl()
        page.update()

    page.add(*telas)
    atualizar_tudo()


ft.run(main)