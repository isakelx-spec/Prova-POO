# Catálogo de produtos e preços
CARDAPIO = {
    "Brigadeiro Gourmet (un)": 4.50,
    "Bolo de Pote Chocolate": 12.00,
    "Brownie Recheado": 9.50,
    "Torta de Limão (fatia)": 14.00,
    "Coxinha de Morango": 8.50,
}

# Relação dos arquivos de imagem para a página do cardápio visual
IMAGENS_CARDAPIO = {
    "Brigadeiro Gourmet (un)": "img/brigadeiro.png",
    "Bolo de Pote Chocolate": "img/bolo.png",
    "Brownie Recheado": "img/brownie.png",
    "Torta de Limão (fatia)": "img/torta.png",
    "Coxinha de Morango": "img/coxinha.png",
}


class Pedido:

    def __init__(self):
        self.__itens = []

    def adicionar_item(self, nome_doce, preco_unitario, quantidade):
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        subtotal = preco_unitario * quantidade
        self.__itens.append((nome_doce, quantidade, subtotal))

    def listar_itens(self):
        return list(self.__itens)

    def calcular_total(self):
        return sum(subtotal for _, _, subtotal in self.__itens)

    def limpar_pedido(self):
        self.__itens.clear()


