from modelos.restaurante import Restaurante

restaurante1 = Restaurante("Pizzaria Bella", "Italiana")
restaurante1.receber_avaliacao("João", 5)
restaurante1.receber_avaliacao("Maria", 4)
restaurante1.receber_avaliacao("Carlos", 2)
restaurante1.receber_avaliacao("Ana", 3)
restaurante1.alterar_status()
# restaurante2 = Restaurante("Sushi World", "Japonesa")
# restaurante3 = Restaurante("Bistro Francês", "Francesa")
# restaurante4 = Restaurante("Churrascaria Gaúcha", "Brasileira")


def main():
  Restaurante.listar_restaurantes()


if __name__ == "__main__":
    main()
