import copy
from collections import deque
import pulp

def clustering_bt(grafo, k):
    distancias = calcular_distancias(grafo)
    sol_parcial = [set() for _ in range(k)]
    return _clustering_bt(grafo, grafo.obtener_vertices(), k, 1,0, distancias,sol_parcial, 0, [], float('inf'))
    
def _clustering_bt(grafo, vertices, k, k_actual, actual, distancias, sol_parcial, distancia_parcial, sol_optima, distancia_optima):
    if actual >= len(vertices):
        if distancia_parcial < distancia_optima:
           return copy.deepcopy(sol_parcial), distancia_parcial
        return sol_optima, distancia_optima

    restantes = len(vertices) - actual
    clusters_vacios = k - k_actual

    if restantes <= clusters_vacios:
        for i in range(restantes):
            sol_parcial[k_actual + i].add(vertices[actual + i])
        return copy.deepcopy(sol_parcial), distancia_parcial
    
    v = vertices[actual]
    
    for i in range(k_actual):
        max_dist_v = calcular_max_dist(v, sol_parcial[i], distancias)
        if max_dist_v < distancia_optima:
            sol_parcial[i].add(v)
            sol_optima, distancia_optima = _clustering_bt(
                grafo,
                vertices,
                k,
                min(max(k_actual,i+2),k),
                actual+1,
                distancias,
                sol_parcial,
                max(max_dist_v, distancia_parcial),
                sol_optima,
                distancia_optima
                )
            sol_parcial[i].remove(v)
            
    return sol_optima, distancia_optima


def calcular_max_dist(actual, cluster, distancias):
    maximo = 0
    for v in cluster:
        maximo = max(maximo, distancias[actual][v])
    return maximo

    
def calcular_distancias(grafo):
    distancias = {}
    for v in grafo.obtener_vertices():
        distancias[v] = calcular_distancia_bfs(grafo, v)
        
    return distancias
        
def calcular_distancia_bfs(grafo, inicio):

    distancias = {inicio: 0}
    cola = deque([inicio])
    visitados_bfs = {inicio}

    while cola:
        v = cola.popleft()
        for w in grafo.adyacentes(v):
            if w not in visitados_bfs:
                distancias[w] = distancias[v] + 1
                visitados_bfs.add(w)
                cola.append(w)
    return distancias
    
        

def clustering_pl(grafo, k):
    distancias = calcular_distancias(grafo)
    vertices = grafo.obtener_vertices()
    M = -1

    for v in vertices:
        M = max(M, max(distancias[v].values()))

    #creo modelo a minimizar
    modelo = pulp.LpProblem("Min_Clustering_por_bajo_diametro", pulp.LpMinimize)

    #una variable binaria x vertice x cluster
    X = {}
    for v in vertices:
        for cluster in range(k):
            X[(v, cluster)] = pulp.LpVariable("X_" + str(v) + str(cluster), cat='Binary')

    # una variable entera x distancia maxima en cluster cluster
    Y = {}
    for cluster in range(k):
        Y[cluster] = pulp.LpVariable("Y_" + str(cluster), cat='Integer')

    Z = pulp.LpVariable("Z", cat='Integer')

    #agrego funcion objetivo
    modelo += Z

    #una restriccion x vertice
    for v in vertices:
        modelo += pulp.lpSum([X[(v, cluster)] for cluster in range(k)]) == 1

    #una restriccion x distancia entre vertices x cluster
    for cluster in range(k):
        modelo += Y[cluster] >= 0
        modelo += Z >= Y[cluster]
        for v in vertices:
            for w in vertices:
                modelo += Y[cluster] >= distancias[v][w] - (1 - X[(v, cluster)]) * M - (1 - X[(w, cluster)]) * M

    modelo.solve(pulp.PULP_CBC_CMD(msg=False))
    clusters = [set() for _ in range(k)]
    for v in vertices:
        for cluster in range(k):
            if pulp.value(X[(v, cluster)]) == 1:
                clusters[cluster].add(v)
    max_dist = pulp.value(modelo.objective)
    return clusters, max_dist

def clustering_greedy(grafo, k):
    clusters = [set() for _ in range(k)]
    vertices = grafo.obtener_vertices()
    distancias = calcular_distancias(grafo)
    max_dist = 0

    for v in vertices:
        dist_min = float('inf')
        min_cluster = -1

        for i in range(k):
            dist = calcular_max_dist(v, clusters[i], distancias)
            if dist < dist_min:
                dist_min = dist
                min_cluster = i

        clusters[min_cluster].add(v)
        max_dist = max(max_dist, dist_min)

    return clusters, max_dist
