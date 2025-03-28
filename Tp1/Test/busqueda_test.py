from Tp1.busqueda import Busqueda
import unittest

class BusquedaTest(unittest.TestCase):
    @staticmethod
    def __formatear_resultados(ruta):
        resultado = []
        with open(ruta, "r") as archivo:
            longitud = int(archivo.readline())

            for i in range(longitud):
                linea = archivo.readline().split(",")
                resultado.append((int(linea[0]), (int(linea[1]), int(linea[2]))))
        return resultado
    
    def test_5_es(self):
        busqueda = Busqueda("5-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("5-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_5_no_es(self):
        busqueda = Busqueda("5-no-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("5-no-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_10_es(self):
        busqueda = Busqueda("10-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("10-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_10_no_es(self):
        busqueda = Busqueda("10-no-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("10-no-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_50_es(self):
        busqueda = Busqueda("50-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("50-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_50_no_es(self):
        busqueda = Busqueda("50-no-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("50-no-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_100_es(self):
        busqueda = Busqueda("100-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("100-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_100_no_es(self):
        busqueda = Busqueda("100-no-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("100-no-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_500_es(self):
        busqueda = Busqueda("500-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("500-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_500_no_es(self):
        busqueda = Busqueda("500-no-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("500-no-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_1000_es(self):
        busqueda = Busqueda("1000-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("1000-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_1000_no_es(self):
        busqueda = Busqueda("1000-no-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("1000-no-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_5000_es(self):
        busqueda = Busqueda("5000-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("5000-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)

    def test_5000_no_es(self):
        busqueda = Busqueda("5000-no-es.txt")
        resultado_real = busqueda.buscar_rata()
        resultado_esperado = self.__formatear_resultados("5000-no-es-resultado.txt")
        self.assertEqual(resultado_real, resultado_esperado)


if __name__ == "__main__":
    unittest.main()