from busqueda import Busqueda
import unittest

class BusquedaTest(unittest.TestCase):
    def __formatear_resultados(self, ruta):
        resultado = []
        with open(ruta, "r") as archivo:
            longitud = int(archivo.readline())

            for i in range(longitud):
                linea = archivo.readline().split(",")
                resultado.append((int(linea[0]), (int(linea[1]), int(linea[2]))))
            return resultado

    def archivos_testear(self, ruta_datos, ruta_resultados):
        busqueda = Busqueda()
        resultado_obtenido = busqueda.buscar_rata(ruta_datos)
        resultado_esperado = self.__formatear_resultados(ruta_resultados)
        self.assertEqual(len(resultado_obtenido), len(resultado_esperado))

        fallo = False
        i = 0

        while not fallo and i < len(resultado_obtenido):
            if not (resultado_obtenido[i] == resultado_esperado[i]):
                tiempo_inicio_obtenido = resultado_esperado[i][1][0] - resultado_esperado[i][1][1]
                tiempo_fin_obtenido = resultado_esperado[i][1][0] + resultado_esperado[i][1][1]

                if not (tiempo_inicio_obtenido < resultado_esperado[i][0] < tiempo_fin_obtenido):
                    fallo = True

            i += 1

        self.assertFalse(fallo)


        print("Test " + ruta_datos + " completado\n")
    
    def test_5_es(self):
        self.archivos_testear("data/5-es.txt", "data/5-es-resultado.txt")

    def test_5_no_es(self):
        self.archivos_testear("data/5-no-es.txt", "data/no-es-resultado.txt")

    def test_10_es(self):
        self.archivos_testear("data/10-es.txt", "data/10-es-resultado.txt")

    def test_10_no_es(self):
        self.archivos_testear("data/10-no-es.txt", "data/no-es-resultado.txt")

    def test_10_es_bis(self):
        self.archivos_testear("data/10-es-bis.txt", "data/10-es-bis-resultado.txt")

    def test_10_no_es_bis(self):
        self.archivos_testear("data/10-no-es-bis.txt", "data/no-es-resultado.txt")

    def test_50_es(self):
        self.archivos_testear("data/50-es.txt", "data/50-es-resultado.txt")

    def test_50_no_es(self):
        self.archivos_testear("data/50-no-es.txt", "data/no-es-resultado.txt")

    def test_100_es(self):
        self.archivos_testear("data/100-es.txt", "data/100-es-resultado.txt")

    def test_100_no_es(self):
        self.archivos_testear("data/100-no-es.txt", "data/no-es-resultado.txt")

    def test_500_es(self):
        self.archivos_testear("data/500-es.txt", "data/500-es-resultado.txt")

    def test_500_no_es(self):
        self.archivos_testear("data/500-no-es.txt", "data/no-es-resultado.txt")

    def test_1000_es(self):
        self.archivos_testear("data/1000-es.txt", "data/1000-es-resultado.txt")

    def test_1000_no_es(self):
        self.archivos_testear("data/1000-no-es.txt", "data/no-es-resultado.txt")

    def test_5000_es(self):
        self.archivos_testear("data/5000-es.txt", "data/5000-es-resultado.txt")

    def test_5000_no_es(self):
        self.archivos_testear("data/5000-no-es.txt", "data/no-es-resultado.txt")


if __name__ == "__main__":
    unittest.main()