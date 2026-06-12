import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from shared.utils import es_primo, valor_modal as _valor_modal, conversion_grados as _conversion_grados, factorial as _factorial


class Herramientas:
    def __init__(self, lista_numeros):
        self.lista = lista_numeros

    def verifica_primo(self):
        '''
        Explico lo que hace la funcion
        '''
        for i in self.lista:
            if (es_primo(i)):
                print('El elemento', i, 'SI es un numero primo')
            else:
                print('El elemento', i, 'NO es un numero primo')

    def conversion_grados(self, origen, destino):
        for i in self.lista:
            print(i, 'grados', origen, 'son', _conversion_grados(i, origen, destino),'grados',destino)
    
    def factorial(self):
        for i in self.lista:
            print('El factorial de ', i, 'es', _factorial(i))

    def valor_modal(self, menor):
        if len(self.lista) == 0:
            return None
        return _valor_modal(self.lista, menor)
