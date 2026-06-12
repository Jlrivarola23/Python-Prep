"""
Unit tests for module 07 - Clases & OOP (herramientas.py).

Tests the Herramientas class methods:
- verifica_primo (prints results for each element)
- valor_modal
- conversion_grados (prints results for each element)
- factorial (prints results for each element)
"""
import sys
import os
import unittest
import importlib.util
from io import StringIO

# Use importlib to avoid module name collision with 08's herramientas.py
_spec = importlib.util.spec_from_file_location(
    'herramientas_07',
    os.path.join(os.path.dirname(__file__), '..', '07 - Clases & OOP', 'herramientas.py')
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
Herramientas = _module.Herramientas


class TestHerramientasVerificaPrimo(unittest.TestCase):

    def test_primos_en_lista(self):
        h = Herramientas([2, 3, 4, 5, 6, 7])
        captured = StringIO()
        sys.stdout = captured
        h.verifica_primo()
        sys.stdout = sys.__stdout__
        output = captured.getvalue()
        self.assertIn('2 SI es un numero primo', output)
        self.assertIn('3 SI es un numero primo', output)
        self.assertIn('5 SI es un numero primo', output)
        self.assertIn('7 SI es un numero primo', output)
        self.assertIn('4 NO es un numero primo', output)
        self.assertIn('6 NO es un numero primo', output)

    def test_lista_sin_primos(self):
        h = Herramientas([4, 6, 8, 9, 10])
        captured = StringIO()
        sys.stdout = captured
        h.verifica_primo()
        sys.stdout = sys.__stdout__
        output = captured.getvalue()
        self.assertNotIn('SI es un numero primo', output)


class TestHerramientasValorModal(unittest.TestCase):

    def test_moda_menor(self):
        h = Herramientas([1, 1, 2, 5, 8, 8, 9, 11, 15, 16, 16, 16, 18, 20])
        moda, repe = h.valor_modal(True)
        self.assertEqual(moda, 16)
        self.assertEqual(repe, 3)

    def test_moda_mayor(self):
        h = Herramientas([1, 1, 2, 5, 8, 8, 9, 11, 15, 16, 16, 16, 18, 20])
        moda, repe = h.valor_modal(False)
        self.assertEqual(moda, 16)
        self.assertEqual(repe, 3)

    def test_lista_vacia(self):
        h = Herramientas([])
        resultado = h.valor_modal(True)
        self.assertIsNone(resultado)

    def test_empate_menor(self):
        h = Herramientas([3, 3, 7, 7, 10])
        moda, repe = h.valor_modal(True)
        self.assertEqual(repe, 2)
        self.assertEqual(moda, 3)

    def test_empate_mayor(self):
        h = Herramientas([3, 3, 7, 7, 10])
        moda, repe = h.valor_modal(False)
        self.assertEqual(repe, 2)
        # menor=False sorts reverse, so 7 (larger tied value) is found first
        self.assertEqual(moda, 7)


class TestHerramientasConversionGrados(unittest.TestCase):

    def test_celsius_a_farenheit(self):
        h = Herramientas([0, 100])
        captured = StringIO()
        sys.stdout = captured
        h.conversion_grados('celsius', 'farenheit')
        sys.stdout = sys.__stdout__
        output = captured.getvalue()
        self.assertIn('32.0', output)
        self.assertIn('212.0', output)

    def test_celsius_a_kelvin(self):
        h = Herramientas([0, 100])
        captured = StringIO()
        sys.stdout = captured
        h.conversion_grados('celsius', 'kelvin')
        sys.stdout = sys.__stdout__
        output = captured.getvalue()
        self.assertIn('273.15', output)
        self.assertIn('373.15', output)


class TestHerramientasFactorial(unittest.TestCase):

    def test_factorial_lista(self):
        h = Herramientas([1, 2, 3, 4, 5])
        captured = StringIO()
        sys.stdout = captured
        h.factorial()
        sys.stdout = sys.__stdout__
        output = captured.getvalue()
        self.assertIn('El factorial de  1 es 1', output)
        self.assertIn('El factorial de  2 es 2', output)
        self.assertIn('El factorial de  3 es 6', output)
        self.assertIn('El factorial de  4 es 24', output)
        self.assertIn('El factorial de  5 es 120', output)

    def test_factorial_negativo(self):
        h = Herramientas([-1, -2])
        captured = StringIO()
        sys.stdout = captured
        h.factorial()
        sys.stdout = sys.__stdout__
        output = captured.getvalue()
        self.assertIn('El numero debe ser pisitivo', output)


if __name__ == '__main__':
    unittest.main()
