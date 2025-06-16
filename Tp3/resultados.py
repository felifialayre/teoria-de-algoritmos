import unittest

from clustering_test import ClusteringTest
from set_gen import SetGen
from clustering import clustering_bt
from louvain import louvain
from clustering import calcular_distancias
from clustering import calcular_max_dist
from validador_clustering import validador_clustering
from clustering import clustering_greedy

def generar_datos_tests():
    rutas = [
        "data/10_3.txt",
        "data/10_3.txt",
        "data/22_3.txt",
        "data/22_3.txt",
        "data/22_3.txt",
        "data/22_5.txt",
        "data/22_5.txt",
        "data/30_3.txt",
        "data/30_3.txt",
        "data/30_5.txt",
        "data/40_5.txt",
        "data/45_3.txt",
        "data/50_3.txt"
    ]
    lista_k = [2, 5, 3, 10, 4, 2, 7, 2, 6, 5, 3, 7, 3]

    datos = []

    for i in range(len(rutas)):
        clustering_test = ClusteringTest()
        aristas = clustering_test.leer_archivo(rutas[i])
        grafo = clustering_test.construir_grafo(aristas)
        datos.append((grafo, lista_k[i]))

    return datos

def generar_datos_generadores():
    set_gen = SetGen()
    datos = []

    for V in range(2, 25):
        for k in range(1, 6):
            datos.append((set_gen.generador_grafo_completo(V), k))
            datos.append((set_gen.generador_R_cliques(V, k), k))
            datos.append((set_gen.generador_lista(V), k))
    return datos

def resultados_optimos():
    resultados_tests = [2, 1, 2, 1, 2, 2, 1, 3, 2, 2, 2, 3, 3]
    datos_generadores = generar_datos_generadores()
    resultados_generadores = []

    for grafo, k in datos_generadores:
        resultados_generadores.append(clustering_bt(grafo, k)[1])

    with open("resultados/optimos.txt", "w") as archivo:
        archivo.write("Resultados tests\n\n")

        for C in resultados_tests:
            archivo.write(str(C) + "\n")

        archivo.write("\nResultados generadores\n\n")

        for C in resultados_generadores:
            archivo.write(str(C) + "\n")


def resultados_louvain():
    datos_tests = generar_datos_tests()
    resultados_tests = []
    datos_generadores = generar_datos_generadores()
    resultados_generadores = []

    for grafo, k in datos_tests:
        resultado = louvain(grafo, k)
        clusters = crear_clusters(resultado)
        resultados_tests.append(calcular_C(grafo, clusters))

    for grafo, k in datos_generadores:
        resultado = louvain(grafo, k)
        clusters = crear_clusters(resultado)
        resultados_generadores.append(calcular_C(grafo, clusters))

    with open("resultados/louvain.txt", "w") as archivo:
        archivo.write("Resultados tests\n\n")

        for C in resultados_tests:
            archivo.write(str(C) + "\n")

        archivo.write("\nResultados generadores\n\n")

        for C in resultados_generadores:
            archivo.write(str(C) + "\n")

def resultados_greedy():
    datos_tests = generar_datos_tests()
    resultados_tests = []
    datos_generadores = generar_datos_generadores()
    resultados_generadores = []

    for grafo, k in datos_tests:
        resultado = clustering_greedy(grafo, k)
        resultados_tests.append(resultado[1])

    for grafo, k in datos_generadores:
        resultado = clustering_greedy(grafo, k)
        resultados_generadores.append(resultado[1])

    with open("resultados/greedy.txt", "w") as archivo:
        archivo.write("Resultados tests\n\n")

        for C in resultados_tests:
            archivo.write(str(C) + "\n")

        archivo.write("\nResultados generadores\n\n")

        for C in resultados_generadores:
            archivo.write(str(C) + "\n")

def calcular_C(grafo, clusters):
    C = 0
    distancias = calcular_distancias(grafo)

    for cluster in clusters.values():
        C = max(C, calcular_max_dist_cluster(cluster, distancias))

    return C

def crear_clusters(particiones):
    clusters = {}

    for v, cluster in particiones.items():
        if cluster not in clusters:
            clusters[cluster] = set()
        clusters[cluster].add(v)

    return clusters

def calcular_max_dist_cluster(cluster, distancias):
    max_dist = 0

    for v in cluster:
        max_dist = max(max_dist, calcular_max_dist(v, cluster, distancias))

    return max_dist

def calcular_k_aprox_louvain():
    with open("resultados/louvain.txt", "r") as ar_louvain:
        with open("resultados/optimos.txt", "r") as ar_optimos:
            lineas_louvain = ar_louvain.readlines()
            lineas_optimos = ar_optimos.readlines()
            max_k = -1

            for i in range(2, 15):
                resul_opt = int(lineas_optimos[i])

                if resul_opt == 0:
                    continue
                k = int(lineas_louvain[i]) / resul_opt
                max_k = max(max_k, k)

            for i in range(18, 363):
                resul_opt = int(lineas_optimos[i])

                if resul_opt == 0:
                    continue
                k = int(lineas_louvain[i]) / resul_opt
                max_k = max(max_k, k)

    return max_k

def calcular_k_aprox_greedy():
    with open("resultados/greedy.txt", "r") as ar_greedy:
        with open("resultados/optimos.txt", "r") as ar_optimos:
            lineas_greedy = ar_greedy.readlines()
            lineas_optimos = ar_optimos.readlines()
            max_k = -1

            for i in range(2, 15):
                resul_opt = int(lineas_optimos[i])

                if resul_opt == 0:
                    continue
                k = int(lineas_greedy[i]) / resul_opt
                max_k = max(max_k, k)

            for i in range(18, 363):
                resul_opt = int(lineas_optimos[i])

                if resul_opt == 0:
                    continue
                k = int(lineas_greedy[i]) / resul_opt
                max_k = max(max_k, k)

    return max_k

def main():
    resultados_optimos()
    resultados_louvain()
    resultados_greedy()
    k_louvain = calcular_k_aprox_louvain()
    k_greedy = calcular_k_aprox_greedy()
    with open("resultados/aproximaciones.txt", "w") as archivo:
        archivo.write("Tasa louvain: " + str(k_louvain) + "\n")
        archivo.write("Tasa greedy: " + str(k_greedy) + "\n")

if __name__ == "__main__":
    main()

class ResultadosTests(unittest.TestCase):
    def test_louvain(self):
        with open("resultados/louvain.txt", "r") as ar_louvain:
            with open("resultados/optimos.txt", "r") as ar_optimos:
                lineas_louvain = ar_louvain.readlines()
                lineas_optimos = ar_optimos.readlines()

                for i in range(2, 15):
                    self.assertGreaterEqual(int(lineas_louvain[i]), int(lineas_optimos[i]))

                for i in range(18, 363):
                    self.assertGreaterEqual(int(lineas_louvain[i]), int(lineas_optimos[i]))

    def test_resultados_louvain(self):
        datos_tests = generar_datos_tests()
        datos_generadores = generar_datos_generadores()

        for grafo, k in datos_tests:
            resultado = louvain(grafo, k)
            clusters = crear_clusters(resultado)
            C = calcular_C(grafo, clusters)
            self.assertTrue(validador_clustering(grafo, clusters.values(), k, C))

        for grafo, k in datos_generadores:
            resultado = louvain(grafo, k)
            clusters = crear_clusters(resultado)
            C = calcular_C(grafo, clusters)
            self.assertTrue(validador_clustering(grafo, clusters.values(), k, C))

    def test_greedy(self):
        with open("resultados/greedy.txt", "r") as ar_greedy:
            with open("resultados/optimos.txt", "r") as ar_optimos:
                lineas_greedy = ar_greedy.readlines()
                lineas_optimos = ar_optimos.readlines()

                for i in range(2, 15):
                    self.assertGreaterEqual(int(lineas_greedy[i]), int(lineas_optimos[i]))

                for i in range(18, 363):
                    self.assertGreaterEqual(int(lineas_greedy[i]), int(lineas_optimos[i]))

    def test_resultados_greedy(self):
        datos_tests = generar_datos_tests()
        datos_generadores = generar_datos_generadores()

        for grafo, k in datos_tests:
            resultado = clustering_greedy(grafo, k)
            self.assertTrue(validador_clustering(grafo, resultado[0], k, resultado[1]))

        for grafo, k in datos_generadores:
            resultado = clustering_greedy(grafo, k)
            self.assertTrue(validador_clustering(grafo, resultado[0], k, resultado[1]))
