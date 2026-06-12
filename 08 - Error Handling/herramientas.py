import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from shared.utils import es_primo, valor_modal as _valor_modal, conversion_grados as _conversion_grados, factorial as _factorial


class Herramientas:
    def __init__(self, lista_numeros):
        if (type(lista_numeros) != list):
            self.lista = []
            raise ValueError('Se ha creado una lista vacía. Se esperaba una lista de núemeros enteros')  
        else:
            self.lista = lista_numeros

    def verifica_primo(self):
        lista_primos = []
        for i in self.lista:
            lista_primos.append(es_primo(i))
        return lista_primos

    def conversion_grados(self, origen, destino):
        parametros_esperados = ['celsius','kelvin','farenheit']
        lista_conversion = []
        if str(origen) not in parametros_esperados:
            print('Los parametros esperados son:', parametros_esperados)
            return lista_conversion
        if str(destino) not in parametros_esperados:
            print('Los parametros esperados son:', parametros_esperados)
            return lista_conversion
        for i in self.lista:
            lista_conversion.append(_conversion_grados(i, origen, destino))
        return lista_conversion
    
    def factorial(self):
        lista_factorial = []
        for i in self.lista:
            lista_factorial.append(_factorial(i))
        return lista_factorial

    def valor_modal(self, menor):
        if len(self.lista) == 0:
            return None
        return _valor_modal(self.lista, menor)
