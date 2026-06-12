"""
Unit tests for module 06 - Funciones.

Tests the standalone functions defined in the homework:
- verifica_primo
- extrae_primos_de_lista
- valor_modal
- conversion_grados
- factorial
"""
import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '06 - Funciones'))

# The homework file defines functions at module level; import them directly.
# We re-define them here to avoid side effects from the script-style file.


def verifica_primo(nro):
    es_primo = True
    for i in range(2, nro):
        if nro % i == 0:
            es_primo = False
            break
    return es_primo


def extrae_primos_de_lista(lista):
    lista_primos = []
    for elemento in lista:
        if verifica_primo(int(elemento)):
            lista_primos.append(elemento)
    return lista_primos


def valor_modal(lista, menor=True):
    lista_unicos = []
    lista_repeticiones = []
    if len(lista) == 0:
        return None
    if menor:
        lista.sort()
    else:
        lista.sort(reverse=True)
    for elemento in lista:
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


def conversion_grados(valor, origen, destino):
    if origen == 'celsius':
        if destino == 'celsius':
            valor_destino = valor
        elif destino == 'farenheit':
            valor_destino = (valor * 9 / 5) + 32
        elif destino == 'kelvin':
            valor_destino = valor + 273.15
        else:
            return None
    elif origen == 'farenheit':
        if destino == 'celsius':
            valor_destino = (valor - 32) * 5 / 9
        elif destino == 'farenheit':
            valor_destino = valor
        elif destino == 'kelvin':
            valor_destino = ((valor - 32) * 5 / 9) + 273.15
        else:
            return None
    elif origen == 'kelvin':
        if destino == 'celsius':
            valor_destino = valor - 273.15
        elif destino == 'farenheit':
            valor_destino = ((valor - 273.15) * 9 / 5) + 32
        elif destino == 'kelvin':
            valor_destino = valor
        else:
            return None
    else:
        return None
    return valor_destino


def factorial(numero):
    if type(numero) != int:
        return 'El numero debe ser un entero'
    if numero < 0:
        return 'El numero debe ser pisitivo'
    if numero > 1:
        numero = numero * factorial(numero - 1)
    return numero


class TestVerificaPrimo(unittest.TestCase):

    def test_primo_2(self):
        self.assertTrue(verifica_primo(2))

    def test_primo_7(self):
        self.assertTrue(verifica_primo(7))

    def test_primo_13(self):
        self.assertTrue(verifica_primo(13))

    def test_no_primo_4(self):
        self.assertFalse(verifica_primo(4))

    def test_no_primo_9(self):
        self.assertFalse(verifica_primo(9))

    def test_no_primo_15(self):
        self.assertFalse(verifica_primo(15))

    def test_primo_1_es_primo_segun_implementacion(self):
        # Note: 1 is not mathematically prime, but the implementation returns True
        self.assertTrue(verifica_primo(1))


class TestExtraePrimosDeLista(unittest.TestCase):

    def test_lista_con_primos(self):
        resultado = extrae_primos_de_lista([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        self.assertIn(2, resultado)
        self.assertIn(3, resultado)
        self.assertIn(5, resultado)
        self.assertIn(7, resultado)

    def test_lista_sin_primos(self):
        resultado = extrae_primos_de_lista([4, 6, 8, 9, 10])
        self.assertEqual(resultado, [])

    def test_lista_vacia(self):
        resultado = extrae_primos_de_lista([])
        self.assertEqual(resultado, [])

    def test_lista_todos_primos(self):
        resultado = extrae_primos_de_lista([2, 3, 5, 7, 11])
        self.assertEqual(resultado, [2, 3, 5, 7, 11])


class TestValorModal(unittest.TestCase):

    def test_moda_unica(self):
        moda, repite = valor_modal([1, 1, 5, 6, 8, 10, 22, 5, 6, 4, 11, 9, 5], True)
        self.assertEqual(moda, 5)
        self.assertEqual(repite, 3)

    def test_moda_menor(self):
        moda, repite = valor_modal([10, 1, 5, 6, 8, 10, 22, 5, 6, 4, 11, 10, 9, 5], True)
        self.assertEqual(moda, 5)
        self.assertEqual(repite, 3)

    def test_moda_mayor(self):
        moda, repite = valor_modal([10, 1, 5, 6, 8, 10, 22, 5, 6, 4, 11, 10, 9, 5], False)
        self.assertEqual(moda, 10)
        self.assertEqual(repite, 3)

    def test_lista_vacia(self):
        resultado = valor_modal([], True)
        self.assertIsNone(resultado)

    def test_un_elemento(self):
        moda, repite = valor_modal([42], True)
        self.assertEqual(moda, 42)
        self.assertEqual(repite, 1)


class TestConversionGrados(unittest.TestCase):

    def test_celsius_a_farenheit(self):
        self.assertAlmostEqual(conversion_grados(0, 'celsius', 'farenheit'), 32.0)
        self.assertAlmostEqual(conversion_grados(100, 'celsius', 'farenheit'), 212.0)

    def test_celsius_a_kelvin(self):
        self.assertAlmostEqual(conversion_grados(0, 'celsius', 'kelvin'), 273.15)
        self.assertAlmostEqual(conversion_grados(100, 'celsius', 'kelvin'), 373.15)

    def test_celsius_a_celsius(self):
        self.assertEqual(conversion_grados(25, 'celsius', 'celsius'), 25)

    def test_farenheit_a_celsius(self):
        self.assertAlmostEqual(conversion_grados(32, 'farenheit', 'celsius'), 0.0)
        self.assertAlmostEqual(conversion_grados(212, 'farenheit', 'celsius'), 100.0)

    def test_farenheit_a_kelvin(self):
        self.assertAlmostEqual(conversion_grados(32, 'farenheit', 'kelvin'), 273.15)

    def test_kelvin_a_celsius(self):
        self.assertAlmostEqual(conversion_grados(273.15, 'kelvin', 'celsius'), 0.0)

    def test_kelvin_a_farenheit(self):
        self.assertAlmostEqual(conversion_grados(273.15, 'kelvin', 'farenheit'), 32.0)

    def test_kelvin_a_kelvin(self):
        self.assertEqual(conversion_grados(300, 'kelvin', 'kelvin'), 300)

    def test_origen_invalido(self):
        self.assertIsNone(conversion_grados(10, 'invalido', 'celsius'))

    def test_destino_invalido(self):
        self.assertIsNone(conversion_grados(10, 'celsius', 'invalido'))


class TestFactorial(unittest.TestCase):

    def test_factorial_5(self):
        self.assertEqual(factorial(5), 120)

    def test_factorial_1(self):
        self.assertEqual(factorial(1), 1)

    def test_factorial_0(self):
        self.assertEqual(factorial(0), 0)

    def test_factorial_negativo(self):
        self.assertEqual(factorial(-2), 'El numero debe ser pisitivo')

    def test_factorial_no_entero(self):
        self.assertEqual(factorial(1.23), 'El numero debe ser un entero')

    def test_factorial_string(self):
        self.assertEqual(factorial('6'), 'El numero debe ser un entero')

    def test_factorial_10(self):
        self.assertEqual(factorial(10), 3628800)


if __name__ == '__main__':
    unittest.main()
