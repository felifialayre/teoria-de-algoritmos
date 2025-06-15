from validador_clustering import validador_clustering
import unittest
from grafo import Grafo
from clustering import clustering_bt, clustering_pl

class ClusteringTest(unittest.TestCase):
    def leer_archivo(self, ruta):
        aristas = []

        with open(ruta, "r") as archivo:
            for linea in archivo:
                linea = linea.strip()
                partes = linea.split(",")
                v1 = int(partes[0].strip())
                v2 = int(partes[1].strip())
                aristas.append((v1, v2))

        return aristas

    def construir_grafo(self, aristas):
        grafo = Grafo(es_dirigido = False)
        vertices = set()

        for arista in aristas:
            v, w = arista
            if v not in vertices:
                grafo.agregar_vertice(v)
                vertices.add(v)

            if w not in vertices:
                grafo.agregar_vertice(w)
                vertices.add(w)

            if not grafo.estan_unidos(v,w):
                grafo.agregar_arista(v,w,1)

        return grafo

    def correr_test_BT(self, ruta, k, c):
        aristas= self.leer_archivo(ruta)
        grafo = self.construir_grafo(aristas)
        resultado = clustering_bt(grafo, k)
        self.assertEqual(c, resultado[1])
        self.assertTrue(validador_clustering(grafo, resultado[0], k, c))

    def correr_test_PL(self, ruta, k, c):
        aristas = self.leer_archivo(ruta)
        grafo = self.construir_grafo(aristas)
        resultado = clustering_pl(grafo, k)
        self.assertEqual(c, resultado[1])
        self.assertTrue(validador_clustering(grafo, resultado[0], k, c))


    def test_10_2_BT(self):
        self.correr_test_BT("data/10_3.txt", 2, 2)

    def test_10_2_PL(self):
        self.correr_test_PL("data/10_3.txt", 2, 2)

    def test_10_5_BT(self):
        self.correr_test_BT("data/10_3.txt", 5, 1)

    def test_10_5_PL(self):
        self.correr_test_PL("data/10_3.txt", 5, 1)

    def test_22_3_BT(self):
        self.correr_test_BT("data/22_3.txt", 3, 2)

    def test_22_3_PL(self):
        self.correr_test_PL("data/22_3.txt", 3, 2)

    def test_22_10_BT(self):
        self.correr_test_BT("data/22_3.txt", 10, 1)

    def test_22_10_PL(self):
        self.correr_test_PL("data/22_3.txt", 10, 1)

    def test_22_4_BT(self):
        self.correr_test_BT("data/22_3.txt", 4, 2)

    def test_22_4_PL(self):
        self.correr_test_PL("data/22_3.txt", 4, 2)

    def test_22_2_BT(self):
        self.correr_test_BT("data/22_5.txt", 2, 2)

    def test_22_2_PL(self):
        self.correr_test_PL("data/22_5.txt", 2, 2)

    def test_22_7_BT(self):
        self.correr_test_BT("data/22_5.txt", 7, 1)

    def test_22_7_PL(self):
        self.correr_test_PL("data/22_5.txt", 7, 1)

    def test_30_2_BT(self):
        self.correr_test_BT("data/30_3.txt", 2, 3)

    def test_30_2_PL(self):
        self.correr_test_PL("data/30_3.txt", 2, 3)

    def test_30_6_BT(self):
        self.correr_test_BT("data/30_3.txt", 6, 2)

    def test_30_6_PL(self):
        self.correr_test_PL("data/30_3.txt", 6, 2)

    def test_30_5_BT(self):
        self.correr_test_BT("data/30_5.txt", 5, 2)

    def test_30_5_PL(self):
        self.correr_test_PL("data/30_5.txt", 5, 2)

    def test_40_3_BT(self):
        self.correr_test_BT("data/40_5.txt", 3, 2)

    def test_40_3_PL(self):
        self.correr_test_PL("data/40_5.txt", 3, 2)

    def test_45_7_BT(self):
        self.correr_test_BT("data/45_3.txt", 7, 3)

    def test_45_7_PL(self):
        self.correr_test_PL("data/45_3.txt", 7, 3)

    def test_50_3_BT(self):
        self.correr_test_BT("data/50_3.txt", 3, 3)

    def test_50_3_PL(self):
        self.correr_test_PL("data/50_3.txt", 3, 3)


    #test nuestros???

if __name__ == "__main__":
    unittest.main()