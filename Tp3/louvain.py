import networkx as nx
import community as community_louvain

def louvain(grafo, k):
    graph = crear_graph(grafo)
    particiones = creacion_particiones(grafo)
    particiones_original = particiones
    done = False
    while not done:
        if len(graph.nodes) <= k:
            done = True
        else:
            particiones = move_nodes(graph, particiones)
            done = len(particiones) == len(graph.nodes)

            if not done:
                graph = aggregate_graph(graph, particiones)

                for v, particion in particiones_original.items():
                    particiones_original[v] = particiones[particion]
                particiones = creacion_particiones(graph)

    return graph, particiones

def creacion_particiones(graph):
    particiones = {}
    vertices = graph.nodes
    for v in vertices:
        particiones = {v: v}
    for i in range(graph.number_of_nodes()):
        particiones[i].add(vertices[i])
    return particiones

def aggregate_graph(graph, particiones):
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
    has_changed = True
    while has_changed:
        has_changed = False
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
            if max_delta > 0:
                has_changed = True
    return partitions

def crear_graph(grafo):
    graph = nx.Graph()
    graph.add_nodes_from(grafo.obtener_vertices())
    for v in grafo.obtener_vertices():
        for w in grafo.adyacentes(v):
            if not graph.has_edge(w, v):
                graph.add_edge(v, w)
    return graph