from modelos.avaliacao import Avaliacao

class Restaurante:
  restaurantes = []

  def __init__(self, nome, categoria):
    self.nome = nome
    self.categoria = categoria
    self._ativo = False
    self._avaliacoes = []
    Restaurante.restaurantes.append(self)

  def __str__(self):
    return f"Nome: {self.nome}\nCategoria: {self.categoria}"

  @classmethod
  def listar_restaurantes(cls):
    for restaurante in cls.restaurantes:
      if restaurante._avaliacoes:
        media = f'{restaurante.calcular_media_avaliacoes:.2f}'
      else:
        media = 'Sem avaliacoes no momento'
      print(f'- {restaurante.nome} ({restaurante.categoria}) | Ativo: {restaurante.ativo} | Média Avaliações: {media}')

  @property
  def ativo(self):
    return 'OK' if self._ativo else "X"

  def alterar_status(self):
    self._ativo = not self._ativo

  def receber_avaliacao(self, cliente, nota):
      if nota < 0 or nota > 5:
          return
      avaliacao = Avaliacao(cliente, nota)
      self._avaliacoes.append(avaliacao)

  @property
  def calcular_media_avaliacoes(self):
      if not self._avaliacoes:
          return 0
      total = sum(avaliacao._nota for avaliacao in self._avaliacoes)
      return total / len(self._avaliacoes)
