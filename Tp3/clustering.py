from collections import deque
import pulp
from pulp import LpAffineExpression as Sumatoria
import networkx as nx
import community as community_louvain


def clustering_bt(grafo, k):
    distancias = calcular_distancias(grafo)
    sol_parcial = [set() for _ in range(k)]
    return _clustering_bt(grafo, grafo.obtener_vertices(), k, 1,0, distancias,sol_parcial, 0, [], float('inf'))
    
def _clustering_bt(grafo, vertices, k, k_actual, actual, distancias, sol_parcial, distancia_parcial, sol_optima, distancia_optima):
    if actual >= len(grafo):
        if distancia_parcial < distancia_optima:
           return sol_parcial.deepcopy(), distancia_parcial
        return sol_optima, distancia_optima
    
    v = vertices[actual]
    
    for i in range(k_actual):
        max_dist_v = calcular_max_dist(v, sol_parcial[i], distancias)
        if max_dist_v < distancia_optima:
            sol_parcial[i].add(v)
            sol_optima, distancia_optima = _clustering_bt(
                grafo,
                vertices,
                k,
                min(max(k_actual,i+1),k),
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
    maximo = float('inf')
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
    visitados_bfs = set(inicio)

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
    M = float('inf')

    for v in vertices:
        M = max(M, max(distancias[v].values()))

    #creo modelo a minimizar
    modelo = pulp.LpProblem("Min Clustering por bajo diametro", pulp.LpMinimize)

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
        modelo += Sumatoria([X[(v, cluster)] for cluster in range(k)]) == 1

    #una restriccion x distancia entre vertices x cluster
    for cluster in range(k):
        modelo += Y[cluster] >= 0
        modelo += Z >= Y[cluster]
        for v in vertices:
            for w in vertices:
                modelo += Y[cluster] >= distancias[v][w] - (1 - X[(v, cluster)]) * M - (1 - X[(w, cluster)]) * M

    modelo.solve()
    clusters = [set() for cluster in range(k)]
    for v in vertices:
        for cluster in range(k):
            if X[(v, cluster)] == 1:
                clusters[cluster].add(v)
    max_dist = pulp.value(modelo.objective)
    return clusters, max_dist

def creacion_particiones(graph):
    particiones = {}
    vertices = graph.nodes
    for v in vertices:
        particiones = {v: v}
    for i in range(graph.number_of_nodes()):
        particiones[i].add(vertices[i])
    return particiones

def louvain(grafo, k):
    graph = crear_graph(grafo)
    particiones = creacion_particiones(grafo)
    done = False
    while (not done):
        particiones = move_nodes(graph, particiones)
        done = len(particiones) == len(graph.nodes)

        


        if not done:
            graph = aggregateGraph(graph, particiones)
            if len(graph.nodes) <= k:
                done = True
            particiones = creacion_particiones(graph)

    return graph, particiones



def aggregateGraph(graph, particiones):
    new_graph = nx.Graph()
    subconjuntos = set(v for v in particiones.values())
    new_graph.add_nodes_from(subconjuntos)

    conexiones = {}
    for super_v in subconjuntos:
        for super_w in subconjuntos:
            if (super_w,super_v) in conexiones:
                continue
            conexiones[(super_v, super_w)] = 0

    aristas = list(graph.edges)
    for arista in aristas:
        v, w, peso = arista
        conexiones[(particiones[v], particiones[w])] += graph.get_edge_data(v, w)['weight']

    for arista, peso in conexiones.items():
        new_graph.add_edge(arista[0], arista[1], weight=peso)

    return new_graph


def move_nodes(graph, partitions):
    has_change = True
    while (has_change):
        has_change = False
        old_modularity = community_louvain.modularity(partitions, graph)
        for v in graph.nodes:
            max_delta = 0
            max_partition = partitions[v]
            for w in graph.neighbors(v):
                partitions[v] = partitions[w]
                new_modularity = community_louvain.modularity(partitions, graph)
                delta_modularity =  new_modularity - old_modularity
                if delta_modularity > max_delta:
                    max_delta = delta_modularity
                    max_partition = partitions[w]
            partitions[v] = max_partition
            old_modularity = max_delta + old_modularity
            if (max_delta > 0):
                has_change = True
    return partitions

def crear_graph(grafo):
    graph = nx.Graph()
    graph.add_nodes_from(grafo.obtener_vertices())
    for v in grafo.obtener_vertices():
        for w in grafo.adyacentes(v):
            if not graph.has_edge(w, v):
                graph.add_edge(v, w)
    return graph
