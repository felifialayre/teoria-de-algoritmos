from grafo import Grafo
from collections import deque

def validador_clustering(grafo, clusters, k, C):
    if k < len(clusters): #O(1)
        return False
    vertices_disjuntos = set()
    vertices_grafo = set(grafo.obtener_vertices())
    for cluster in clusters: #O(V)
        for v in cluster:
            if v in vertices_disjuntos or v not in vertices_grafo:
                return False
            vertices_disjuntos.add(v)

    if len(vertices_disjuntos) != len(vertices_grafo): #O(1)
        return False

    return verificar_en_serio(grafo, clusters, C)

def verificar_en_serio(grafo, clusters, C):
    for cluster in clusters: #O(V^2) --> la cantidad de vertices en cada cluster suma la cantidad de vertices totales en G
        verificados = set()
        for v in cluster:
            es_valido = bfs_distancias(grafo, v, cluster - verificados, C)
            if not es_valido:
                return False
            verificados.add(v)
    return True

def bfs_distancias(grafo, inicio, cluster, C): #O(V + E)
    distancias = {inicio: 0}
    cola = deque([inicio])
    visitados_bfs = set(inicio)
    visitados_cluster = set(inicio)

    while cola:
        v = cola.popleft()
        for w in grafo.adyacentes(v):
            if w not in visitados_bfs:
                distancias[w] = distancias[v] + 1
                if w in cluster:
                    if distancias[w] > C:
                        return False
                    visitados_cluster.add(w)

                if len(cluster) == len(visitados_cluster):
                    return True

                visitados_bfs.add(w)
                cola.append(w)

    return False