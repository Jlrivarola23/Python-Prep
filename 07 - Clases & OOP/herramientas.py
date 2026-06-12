class Herramientas:
    def __init__(self, lista_numeros):
        if (type(lista_numeros) != list):
            raise TypeError('Se esperaba una lista de números enteros')
        self.lista = lista_numeros

    def verifica_primo(self):
        '''
        Explico lo que hace la funcion
        '''
        for i in self.lista:
            if (self.__verifica_primo(i)):
                print('El elemento', i, 'SI es un numero primo')
            else:
                print('El elemento', i, 'NO es un numero primo')

    def conversion_grados(self, origen, destino):
        for i in self.lista:
            print(i, 'grados', origen, 'son', self.__conversion_grados(i, origen, destino),'grados',destino)
    
    def factorial(self):
        for i in self.lista:
            print('El factorial de ', i, 'es', self.__factorial(i))

    def __verifica_primo(self, nro):
        es_primo = True
        for i in range(2, nro):
            if nro % i == 0:
                es_primo = False
                break
        return es_primo

    def valor_modal(self, menor):
        lista_unicos = []
        lista_repeticiones = []
        if len(self.lista) == 0:
            return None
        if (menor):
            self.lista.sort()
        else:
            self.lista.sort(reverse=True)
        for elemento in self.lista:
            if elemento in lista_unicos:
                i = lista_unicos.index(elemento)
                lista_repeticiones[i] += 1
            else:
                lista_unicos.append(elemento)
                lista_repeticiones.append(1)
        moda = lista_unicos[0]
        maximo = lista_repeticiones[0]
        for i, elemento in enumerate(lista_unicos):
            if lista_repeticiones[i] > maximo:
                moda = lista_unicos[i]
                maximo = lista_repeticiones[i]
        return moda, maximo

    def __conversion_grados(self, valor, origen, destino):
        parametros_validos = ['celsius', 'farenheit', 'kelvin']
        if origen not in parametros_validos:
            raise ValueError(f'Parámetro de Origen incorrecto: {origen}. Valores esperados: {parametros_validos}')
        if destino not in parametros_validos:
            raise ValueError(f'Parámetro de Destino incorrecto: {destino}. Valores esperados: {parametros_validos}')
        if (origen == 'celsius'):
            if (destino == 'celsius'):
                valor_destino = valor
            elif (destino == 'farenheit'):
                valor_destino = (valor * 9 / 5) + 32
            else:
                valor_destino = valor + 273.15
        elif (origen == 'farenheit'):
            if (destino == 'celsius'):
                valor_destino = (valor - 32) * 5 / 9
            elif (destino == 'farenheit'):
                valor_destino = valor
            else:
                valor_destino = ((valor - 32) * 5 / 9) + 273.15
        else:
            if (destino == 'celsius'):
                valor_destino = valor - 273.15
            elif (destino == 'farenheit'):
                valor_destino = ((valor - 273.15) * 9 / 5) + 32
            else:
                valor_destino = valor
        return valor_destino

    def __factorial(self, numero):
        if(type(numero) != int):
            raise TypeError('El numero debe ser un entero')
        if(numero < 0):
            raise ValueError('El numero debe ser positivo')
        if (numero > 1):
            numero = numero * self.__factorial(numero - 1)
        return numero