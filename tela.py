# CÓDIGO PARA TESTE
from carros import Carro
carros = Carro("VW", "Gol", "AAA-0000", 250)
carros.exibir()
carros.alugar()
carros.exibir()
carros.alugar()
carros.devolver(-200)
carros.devolver(200)
carros.devolver(500)
carros.exibir()