'''1. Enunciado:
Você foi contratado para desenvolver o sistema de uma empresa de locação de
veículos. O sistema deve gerenciar os carros que serão alugados. Para isso, use o
conceito de orientação a objetos, criando uma classe para realizar o controle dos
dados.
Cada carro possui:
 Marca;
 Modelo;
 Placa;
 Valor da diária;
 Quilometragem atual, onde todo veículo cadastrado deve iniciar com
quilometragem = 0;
 Disponibilidade (se o carro está disponível para alugar ou não), onde
todo veículo cadastrado deve iniciar com disponível = true.
O sistema deve possuir as seguintes funcionalidades:
 Exibir as informações do veículo de maneira organizada;
 Realizar o aluguel do carro, somente se o carro estiver disponível;
 Realizar a devolução do carro, somente se o carro estiver alugado,
sendo que na devolução a quilometragem deve ser atualizada com um
valor maior que a quilometragem armazenada atualmente.
Após criar a classe utilizando a linguagem Python, crie outro arquivo para
instanciar a classe e testar os métodos que foram criados. Exemplo de código de teste:
# CÓDIGO PARA TESTE
from carro import Carro
carro = Carro("VW", "Gol", "AAA-0000", 250)
carro.exibir()
carro.alugar()
carro.exibir()
carro.alugar()
carro.devolver(-200)
carro.devolver(200)
carro.devolver(500)
carro.exibir()
* Permitido o uso do GitHub pessoal ou do professor para consulta! *

Boa prova!'''

class Carro:
    def __init__(self, marca, modelo, placa, valorD):
        self.marca = marca
        self.modelo = modelo
        self.placa = placa
        self.__valorD = valorD
        self.__quilometragem = 0 
        self.disponivel = True

    def exibir(self):
        text_aparente = "Disponível" if self.disponivel == True else "Alugado"
        print(f"INFORMAÇÕES DO CARRO\nMarca: {self.marca}\nModelo: {self.modelo}\nPlaca: {self.placa}\nValor da diária: {self.__valorD}\nQuilometragem: {self.__quilometragem}km\nDisponibilidade: {text_aparente}")
    
    def alugar(self):
        if (self.disponivel == True):
            self.disponivel = False
            print("O carro foi alugado")
        else:
            print("O carro não está disponível para alugar")

    