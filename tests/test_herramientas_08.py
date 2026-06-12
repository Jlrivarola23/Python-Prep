"""
Unit tests for module 08 - Error Handling (herramientas.py).

Tests the Herramientas class with improved error handling:
- __init__ validation
- verifica_primo (returns list of booleans)
- conversion_grados (returns list of converted values)
- factorial (returns list of factorials)
- valor_modal
"""
import sys
import os
import unittest
import importlib.util

# Use importlib to avoid module name collision with 07's herramientas.py
_spec = importlib.util.spec_from_file_location(
    'herramientas_08',
    os.path.join(os.path.dirname(__file__), '..', '08 - Error Handling', 'herramientas.py')
)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)
Herramientas = _module.Herramientas


class TestHerramientasInit(unittest.TestCase):

    def test_init_con_lista_valida(self):
        h = Herramientas([1, 2, 3])
        self.assertEqual(h.lista, [1, 2, 3])

    def test_init_con_argumento_no_lista(self):
        with self.assertRaises(ValueError):
            Herramientas('no es una lista')

    def test_init_con_entero(self):
        with self.assertRaises(ValueError):
            Herramientas(123)

    def test_init_con_none(self):
        with self.assertRaises(ValueError):
            Herramientas(None)

    def test_init_lista_vacia(self):
        h = Herramientas([])
        self.assertEqual(h.lista, [])


class TestHerramientasVerificaPrimo(unittest.TestCase):

    def test_lista_mixta(self):
        h = Herramientas([2, 3, 4, 5, 6, 7])
        resultado = h.verifica_primo()
        self.assertEqual(resultado, [True, True, False, True, False, True])

    def test_todos_primos(self):
        h = Herramientas([2, 3, 5, 7, 11, 13])
        resultado = h.verifica_primo()
        self.assertTrue(all(resultado))

    def test_ninguno_primo(self):
        h = Herramientas([4, 6, 8, 9, 10])
        resultado = h.verifica_primo()
        self.assertFalse(any(resultado))

    def test_lista_vacia(self):
        h = Herramientas([])
        resultado = h.verifica_primo()
        self.assertEqual(resultado, [])


class TestHerramientasConversionGrados(unittest.TestCase):

    def test_celsius_a_farenheit(self):
        h = Herramientas([0, 100])
        resultado = h.conversion_grados('celsius', 'farenheit')
        self.assertAlmostEqual(resultado[0], 32.0)
        self.assertAlmostEqual(resultado[1], 212.0)

    def test_celsius_a_kelvin(self):
        h = Herramientas([0, 100])
        resultado = h.conversion_grados('celsius', 'kelvin')
        self.assertAlmostEqual(resultado[0], 273.15)
        self.assertAlmostEqual(resultado[1], 373.15)

    def test_farenheit_a_celsius(self):
        h = Herramientas([32, 212])
        resultado = h.conversion_grados('farenheit', 'celsius')
        self.assertAlmostEqual(resultado[0], 0.0)
        self.assertAlmostEqual(resultado[1], 100.0)

    def test_kelvin_a_celsius(self):
        h = Herramientas([273.15, 373.15])
        resultado = h.conversion_grados('kelvin', 'celsius')
        self.assertAlmostEqual(resultado[0], 0.0)
        self.assertAlmostEqual(resultado[1], 100.0)

    def test_kelvin_a_farenheit(self):
        h = Herramientas([273.15])
        resultado = h.conversion_grados('kelvin', 'farenheit')
        self.assertAlmostEqual(resultado[0], 32.0)

    def test_misma_unidad(self):
        h = Herramientas([50])
        self.assertEqual(h.conversion_grados('celsius', 'celsius'), [50])
        self.assertEqual(h.conversion_grados('farenheit', 'farenheit'), [50])
        self.assertEqual(h.conversion_grados('kelvin', 'kelvin'), [50])

    def test_origen_invalido(self):
        h = Herramientas([10])
        resultado = h.conversion_grados('invalido', 'celsius')
        self.assertEqual(resultado, [])

    def test_destino_invalido(self):
        h = Herramientas([10])
        resultado = h.conversion_grados('celsius', 'invalido')
        self.assertEqual(resultado, [])


class TestHerramientasFactorial(unittest.TestCase):

    def test_factoriales_validos(self):
        h = Herramientas([1, 2, 3, 4, 5])
        resultado = h.factorial()
        self.assertEqual(resultado, [1, 2, 6, 24, 120])

    def test_factorial_con_negativos(self):
        h = Herramientas([-1, -5])
        resultado = h.factorial()
        self.assertEqual(resultado, ['El numero debe ser pisitivo', 'El numero debe ser pisitivo'])

    def test_factorial_lista_vacia(self):
        h = Herramientas([])
        resultado = h.factorial()
        self.assertEqual(resultado, [])

    def test_factorial_grande(self):
        h = Herramientas([10])
        resultado = h.factorial()
        self.assertEqual(resultado, [3628800])


class TestHerramientasValorModal(unittest.TestCase):

    def test_moda_basica(self):
        h = Herramientas([1, 1, 2, 5, 8, 8, 9, 11, 15, 16, 16, 16, 18, 20])
        moda, repe = h.valor_modal(True)
        self.assertEqual(moda, 16)
        self.assertEqual(repe, 3)

    def test_moda_mayor(self):
        h = Herramientas([3, 3, 7, 7, 10])
        moda, repe = h.valor_modal(False)
        self.assertEqual(repe, 2)
        # menor=False sorts reverse, so 7 (larger tied value) is found first
        self.assertEqual(moda, 7)

    def test_moda_menor(self):
        h = Herramientas([3, 3, 7, 7, 10])
        moda, repe = h.valor_modal(True)
        self.assertEqual(repe, 2)
        self.assertEqual(moda, 3)

    def test_lista_vacia(self):
        h = Herramientas([])
        resultado = h.valor_modal(True)
        self.assertIsNone(resultado)

    def test_un_solo_elemento(self):
        h = Herramientas([42])
        moda, repe = h.valor_modal(True)
        self.assertEqual(moda, 42)
        self.assertEqual(repe, 1)


class TestHerramientasCheckpointResuelto(unittest.TestCase):
    """Tests for the solved checkpoint functions in 08 - Error Handling."""

    def setUp(self):
        # Import the solved checkpoint module using importlib
        _cp_spec = importlib.util.spec_from_file_location(
            'checkpoint_Resuelto',
            os.path.join(os.path.dirname(__file__), '..', '08 - Error Handling', 'checkpoint_Resuelto.py')
        )
        _cp_module = importlib.util.module_from_spec(_cp_spec)
        _cp_spec.loader.exec_module(_cp_module)
        self.ch = _cp_module

    def test_factorial_basico(self):
        self.assertEqual(self.ch.Factorial(5), 120)
        self.assertEqual(self.ch.Factorial(1), 1)
        self.assertEqual(self.ch.Factorial(4), 24)

    def test_factorial_invalido(self):
        self.assertIsNone(self.ch.Factorial(0))
        self.assertIsNone(self.ch.Factorial(-3))
        self.assertIsNone(self.ch.Factorial(3.5))
        self.assertIsNone(self.ch.Factorial('texto'))

    def test_es_primo_verdadero(self):
        self.assertTrue(self.ch.EsPrimo(2))
        self.assertTrue(self.ch.EsPrimo(3))
        self.assertTrue(self.ch.EsPrimo(5))
        self.assertTrue(self.ch.EsPrimo(7))
        self.assertTrue(self.ch.EsPrimo(11))
        self.assertTrue(self.ch.EsPrimo(13))

    def test_es_primo_falso(self):
        self.assertFalse(self.ch.EsPrimo(4))
        self.assertFalse(self.ch.EsPrimo(8))
        self.assertFalse(self.ch.EsPrimo(27))
        self.assertFalse(self.ch.EsPrimo(100))

    def test_es_primo_invalido(self):
        self.assertIsNone(self.ch.EsPrimo('texto'))
        self.assertIsNone(self.ch.EsPrimo(3.14))
        self.assertIsNone(self.ch.EsPrimo([1, 2, 3]))

    def test_clase_animal_cumplir_anios(self):
        a = self.ch.ClaseAnimal('perro', 'negro')
        self.assertEqual(a.CumplirAnios(), 1)
        self.assertEqual(a.CumplirAnios(), 2)
        self.assertEqual(a.CumplirAnios(), 3)

    def test_clase_animal_atributos(self):
        a = self.ch.ClaseAnimal('gato', 'blanco')
        self.assertEqual(a.Especie, 'gato')
        self.assertEqual(a.Color, 'blanco')
        self.assertEqual(a.Edad, 0)

    def test_clase_animal_multiples_instancias(self):
        a1 = self.ch.ClaseAnimal('perro', 'negro')
        a2 = self.ch.ClaseAnimal('gato', 'blanco')
        a1.CumplirAnios()
        a1.CumplirAnios()
        a2.CumplirAnios()
        self.assertEqual(a1.Edad, 2)
        self.assertEqual(a2.Edad, 1)


if __name__ == '__main__':
    unittest.main()
