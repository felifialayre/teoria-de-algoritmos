from grafo import Grafo

def validador_R_cliques(grafo, cliques, R):
    if len(cliques) != R: # O(1)
        return False

    vertices_disjuntos = set()
    vertices_grafo = set(grafo.obtener_vertices())
    for clique in cliques:  # O(V)
        for v in clique:
            if v in vertices_disjuntos or v not in vertices_grafo:
                return False
            vertices_disjuntos.add(v)

    if len(vertices_disjuntos) != len(vertices_grafo): #O(1)
        return False

    return verificar_cliques(grafo, cliques)


def verificar_cliques(grafo, cliques):
    for clique in cliques: # O(V^2)
        for i in range(len(clique)):
            for j in range(i + 1, len(clique)):
                if not grafo.estan_unidos(clique[i], clique[j]):
                    return False

    return True