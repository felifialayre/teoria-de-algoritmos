from descifrado import Descifrado
import unittest


class DescifradoTest(unittest.TestCase):
    def setUp(self):
        self.instancia = Descifrado()

    def archivo_testear(self, ruta_diccionario, ruta_textos, ruta_resultado):
        textos = []

        with open(ruta_textos, "r") as archivo:
            linea = archivo.readline()

            while linea:
                textos.append(linea)
                linea = archivo.readline()

        resultados_obtenidos = self.instancia.descifrar_textos(textos, ruta_diccionario)
        resultados_esperados = []

        with open(ruta_resultado, "r") as archivo:
            linea = archivo.readline()

            while linea:
                resultados_esperados.append(linea.strip())
                linea = archivo.readline()

        self.assertEqual(resultados_obtenidos, resultados_esperados)

    def test_lorem_ipsum(self):
        self.archivo_testear("data/lorem_ipsum_words.txt", "data/lorem_ipsum_in.txt", "data/lorem_ipsum_respuesta.txt")

    def test_10_corto(self):
            self.archivo_testear("data/corto.txt", "data/10_in.txt", "data/10_corto_respuesta.txt")

    def test_50_corto(self):
        self.archivo_testear("data/corto.txt", "data/50_in.txt", "data/50_corto_respuesta.txt")

    def test_70_mediano(self):
        self.archivo_testear("data/mediano.txt", "data/70_in.txt", "data/70_mediano_respuesta.txt")

    def test_100_mediano(self):
        self.archivo_testear("data/mediano.txt", "data/100_in.txt", "data/100_mediano_respuesta.txt")

    def test_120_corto(self):
        self.archivo_testear("data/corto.txt", "data/120_in.txt", "data/120_corto_respuesta.txt")

    def test_15_mediano(self):
        self.archivo_testear("data/mediano.txt", "data/15_in.txt", "data/15_mediano_respuesta.txt")

    def test_80_grande(self):
        self.archivo_testear("data/grande.txt", "data/80_in.txt", "data/80_grande_respuesta.txt")

    def test_60_grande(self):
        self.archivo_testear("data/grande.txt", "data/60_in.txt", "data/60_grande_respuesta.txt")

    def test_150_grande(self):
        self.archivo_testear("data/grande.txt", "data/150_in.txt", "data/150_grande_respuesta.txt")

    def test_200_gigante(self):
        self.archivo_testear("data/gigante.txt", "data/200_in.txt", "data/200_gigante_respuesta.txt")

    def test_500_gigante(self):
        self.archivo_testear("data/gigante.txt", "data/500_in.txt", "data/500_gigante_respuesta.txt")

    def test_2000_supergigante(self):
        self.archivo_testear("data/supergigante.txt", "data/2000_in.txt", "data/2000_supergigante_respuesta.txt")

    def test_5000_supergigante(self):
        self.archivo_testear("data/supergigante.txt", "data/5000_in.txt", "data/5000_supergigante_respuesta.txt")

if __name__ == "__main__":
    unittest.main()