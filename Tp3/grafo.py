
class Grafo:

    def __init__(self, es_dirigido=False, vertices_init=[]):
        self.es_dirigido = es_dirigido
        self.vertices={}
        for v in vertices_init:
            self.vertices[v]={}

    def agregar_vertice(self, v):
        if v not in self.vertices:
            self.vertices[v]={}
    
    def borrar_vertice(self,v):
        if v in self.vertices:
            del self.vertices[v]
            for w in self.vertices:
                if v in self.vertices[w]:
                    del self.vertices[w][v]

    def agregar_arista(self,v,w,peso=1):
        if v in self.vertices and w in self.vertices:
            self.vertices[v][w]=peso
            if not self.es_dirigido:
                self.vertices[w][v]=peso
        else:
            raise ValueError("los vertices deben pertenecer al grafo")
    def borrar_arista(self,v,w):
        if v in self.vertices and w in self.vertices[v]:
            del self.vertices[v][w]
            if not self.es_dirigido and v in self.vertices[w]:
                del self.vertices[w][v]
    def estan_unidos(self, v,w):
        return v in self.vertices and w in self.vertices[v]
    def peso_arista(self, v, w):
        if v in self.vertices and w in self.vertices[v]:
            return self.vertices[v][w]
        raise ValueError("la arista debe pertenecer al grafo")
    def obtener_vertices(self):
        return list(self.vertices.keys())
    def adyacentes(self,v):
        if v not in self.vertices:
            raise ValueError("el vertice debe pertenecer al grafo")
        return list(self.vertices[v].keys())