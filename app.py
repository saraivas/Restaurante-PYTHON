from modelos.restaurante import Restaurante
from modelos.cardapio.prato import Prato
from modelos.cardapio.bebida import Bebida

# Criando instâncias para demonstração
restaurante1 = Restaurante("Pizzaria Bella", "Italiana")
# Adicionando itens ao cardápio
prato1 = Prato("Pizza Margherita", 30.0, "Massa fina com molho de tomate, mussarela e manjericão")
bebida1 = Bebida("Refrigerante", 5.0, "500ml")
sobremesa1 = Prato("Tiramisu", 15.0, "Sobremesa italiana com café e mascarpone")
# Adicionando itens ao cardápio do restaurante
restaurante1.adicionar_item_ao_cardapio(prato1)
restaurante1.adicionar_item_ao_cardapio(bebida1)
restaurante1.adicionar_item_ao_cardapio(sobremesa1)
# Aplicando descontos
prato1.aplicar_desconto(10)  # Aplicando desconto de 10% no prato
bebida1.aplicar_desconto(5)  # Aplicando desconto de 5% na bebida
sobremesa1.aplicar_desconto(15)  # Aplicando desconto de 15% na sobremesa

def main():
    restaurante1.listar_cardapio


if __name__ == "__main__":
    main()
