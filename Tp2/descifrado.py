class Descifrado:
    def __init__(self):
        self.palabras = []

    def set_diccionario(self, ruta):
        self.palabras = self.formatear(ruta)

    def descifrar(self, texto):
        resultado_lista = self.__descifrar(texto, self.palabras)

        if resultado_lista:
            resultado_cadena =  " ".join(resultado_lista)
        else:
            resultado_cadena = "No es un mensaje"

        return resultado_cadena

    def formatear(self, ruta):
        cadenas = []

        with open(ruta, "r") as archivo:
            cadena = archivo.readline()

            while cadena:
                cadenas.append(cadena.strip())
                cadena = archivo.readline()

        return cadenas

    def __descifrar(self, texto, palabras):
        palabras_set = set(palabras) # O(n)
        max_len = max(len(p) for p in palabras) # O(n)

        memoria = self.construir_memoria(texto, palabras_set, max_len)

        if not memoria[-1]:
            return []

        return self.reconstruir_solucion(memoria, texto, palabras_set)

    def construir_memoria(self, texto, palabras, max_len):
        n = len(texto)
        memoria = [False] * (n + 1)

        memoria[0] = True

        for i in range(1, n + 1):  # O(n * max_len)
            for j in range(max(0, i - max_len), i):
                if memoria[j] and texto[j:i] in palabras:
                    memoria[i] = True
                    break

        return memoria

    def reconstruir_solucion(self, memoria, texto, palabras):
        palabras_reconstruidas = []
        i = len(memoria) - 1
        ultimo_true = len(memoria) - 1

        while i > 0: # O(n)
            while not memoria[i]:
                i -= 1

            if texto[i:ultimo_true] in palabras:
                palabras_reconstruidas.append(texto[i:ultimo_true])
                ultimo_true = i

            i -= 1

        palabras_reconstruidas.reverse()
        return palabras_reconstruidas