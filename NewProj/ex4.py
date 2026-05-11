## Abusador de OO, uso escessivo de if/else

class FreteMoto:
    def calcular(self, distancia):
        return distancia * 2.0


class FreteCarro:
    def calcular(self, distancia):
        return distancia * 3.5 + 10.0


class FreteCaminhao:
    def calcular(self, distancia):
        return distancia * 8.0 + 50.0


class FreteBicicleta:
    def calcular(self, distancia):
        return distancia * 1.0


class CalculadoraDeFrete:
    def calcular(self, transporte, distancia):
        return transporte.calcular(distancia)