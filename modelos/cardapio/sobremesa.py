from modelos.cardapio.item_cardapio import ItemCardapio

class Sobremesa(ItemCardapio):
    def __init__(self, nome, preco, sabor):
        super().__init__(nome, preco)
        self._sabor = sabor

    def __str__(self):
        return f"Sobremesa: {self._nome}, Preço: R${self._preco:.2f}, Sabor: {self._sabor}"

    def aplicar_desconto(self, percentual):
        desconto = self._preco * (percentual / 100)
        self._preco -= desconto
