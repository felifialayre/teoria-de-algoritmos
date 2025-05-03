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


    #test nuestros

    def test_texto_vacio(self):
        self.assertEqual(self.instancia.descifrar("", ["algo"]), [])

    def test_palabras_vacio(self):
        self.assertEqual(self.instancia.descifrar("algo", []), [])

    def test_texto_una_palabra(self):
        self.assertEqual(self.instancia.descifrar("gato", ["gato"]), ["gato"])

    def test_no_posible(self):
        self.assertEqual(self.instancia.descifrar("gallina", ["gato", "perro"]), [])

    def test_basico(self):
        self.assertEqual(self.instancia.descifrar("perrocasagato", ["perro", "casa", "gato"]),["perro", "casa", "gato"])

    def test_multiple_formas(self):
        self.assertEqual(self.instancia.descifrar("patobaopato", ["pato", "bao"]), ["pato", "bao", "pato"])

    def test_repetidas(self):  # ?
        resultado = self.instancia.descifrar("aaaaaaa", ["a", "aa", "aaa"])
        self.assertEqual("".join(resultado), "aaaaaaa")

    def test_prefijos(self):
        resultado = self.instancia.descifrar("incendio", ["in", "incen", "incendio", "dio"])
        self.assertEqual("".join(resultado), "incendio")

    def test_abc(self):
        resultado = self.instancia.descifrar("ababc", ["a", "ab", "abc", "bab", "c"])
        self.assertEqual("".join(resultado), "".join(["ab", "abc"]))

    def test_palabras_duplicadas(self):  # ?
        self.assertEqual(self.instancia.descifrar("algo", ["a", "l", "g", "o", "a", "l", "g", "o"]),
                         ["a", "l", "g", "o"])

    def test_anidados(self):
        resultado = self.instancia.descifrar("perroscongatos", ["gato", "gatos", "con", "scon", "perro"])
        self.assertEqual("".join(resultado), "perroscongatos")

    def test_gran_diccionario(self):
        palabras = [f"word{i}" for i in range(100000)] + ["ho", "la"]
        self.assertEqual(self.instancia.descifrar("hola", palabras), ["ho", "la"])

    def test_largo_texto(self):
        texto = "a" * 10000
        palabras = ["a", "aa", "aaa", "aaaa", "aaaaa"]
        resultado = self.instancia.descifrar(texto, palabras)
        self.assertEqual("".join(resultado), texto)

    def test_palabras_largas(self):
        palabras = []
        letra = 'a'

        for i in range(10):
            palabras.append(letra * 1000)
            letra = chr(ord(letra) + 1)

        texto = "".join(palabras)
        resultados = self.instancia.descifrar(texto, palabras)
        self.assertEqual("".join(resultados), texto)


if __name__ == "__main__":
    unittest.main()