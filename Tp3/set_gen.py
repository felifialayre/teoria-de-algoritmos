from grafo import Grafo

# - Grafo completo
# - Cliques
# - Lista

# - crece V
# - crece k
# - crece V y K

V_BASE = 20
K_BASE = 5

V_PROPORCION = 1
K_PROPORCION = 4

class SetGen:
    def generador_cliques(self, grafo, v_central, V):
        vertices_nuevos = [i for i in range(len(grafo.obtener_vertices()), len(grafo.obtener_vertices()) + V)]

        for i  in range(V):
            grafo.agregar_vertice(vertices_nuevos[i])

        for i in range(V):
            for j in range(i + 1, V):
                grafo.agregar_arista(vertices_nuevos[i], vertices_nuevos[j])

        grafo.agregar_arista(vertices_nuevos[0], v_central)
        return grafo

    def generador_R_cliques(self, V, R):
        grafo = Grafo()
        v_central = "central"
        grafo.agregar_vertice(v_central)
        tam_clique = (V - 1) // R
        tam_clique_sobrante = (V - 1) % R

        if tam_clique != 0:
            for i in range(R - 1):
                grafo = self.generador_cliques(grafo, v_central, tam_clique)

        grafo = self.generador_cliques(grafo, v_central, tam_clique + tam_clique_sobrante)
        return grafo

    def generador_lista(self, V):
        grafo = Grafo()

        for i in range(V):
            grafo.agregar_vertice(i)

        for i in range(V - 1):
            grafo.agregar_arista(i, i + 1)

        return grafo

    def generador_grafo_completo(self, V):
        grafo = Grafo()
        v = "central"
        grafo.agregar_vertice(v)

        grafo = self.generador_cliques(grafo, v, V)
        grafo.borrar_vertice(v)

        return grafo

    def generar_completo_crece_V(self, N):
        V = N // V_PROPORCION
        K = K_BASE
        return self.generador_grafo_completo(V), K

    def generar_completo_crece_K(self, N):
        V = V_BASE
        K = max(N // K_PROPORCION, 1)
        return self.generador_grafo_completo(V), K

    def generar_completo_crece_V_K(self, N):
        V = N // V_PROPORCION
        K = max(N // K_PROPORCION, 1)
        return self.generador_grafo_completo(V), K

    def generar_cliques_crece_V(self, N):
        V = N // V_PROPORCION
        K = K_BASE
        return self.generador_R_cliques(V, K), K

    def generar_cliques_crece_K(self, N):
        V = V_BASE
        K = max(N // K_PROPORCION, 1)
        return self.generador_R_cliques(V, K), K

    def generar_cliques_crece_V_K(self, N):
        V = N // V_PROPORCION
        K = max(N // K_PROPORCION, 1)
        return self.generador_R_cliques(V, K), K

    def generar_lista_crece_V(self, N):
        V = N // V_PROPORCION
        K = K_BASE
        return self.generador_lista(V), K

    def generar_lista_crece_K(self, N):
        V = V_BASE
        K = max(N // K_PROPORCION, 1)
        return self.generador_lista(V), K

    def generar_lista_crece_V_K(self, N):
        V = N // V_PROPORCION
        K = max(N // K_PROPORCION, 1)
        return self.generador_lista(V), K