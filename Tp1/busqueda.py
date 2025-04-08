class Busqueda:
	def buscar_rata(self, ruta):
		TE, S = self.__recibe_formatea(ruta)
		return self.buscando_rata(TE, S)

	def buscando_rata(self, TE, S):
		TE = sorted(TE, key = lambda te: te[0] + te[1], reverse = False) #0(n*logn) ordenado por tiempo de fin
		apariciones = {}

		for intervalo in TE:
			if intervalo in apariciones:
				apariciones[intervalo]+=1
			else:
				apariciones[intervalo] = 1	

		resultado = []

		for si in S: #0(n^2)
			colocado = False
			i = 0

			while not colocado and i < len(TE): #0(n)

				if apariciones[TE[i]] > 0:
					if si > TE[i][0] + TE[i][1]: #la transaccion no puede ser asignada
						return []
					if si >= TE[i][0] - TE[i][1]: #transaccion compatible
						resultado.append((si,TE[i]))
						apariciones[TE[i]]-=1
						colocado = True
				i += 1

			if not colocado:
				return []
		return resultado	

	def __recibe_formatea(self, ruta):
		with open(ruta, "r") as archivo:
			longitud = int(archivo.readline())
			TE = []
			S = []
			for i in range(longitud):
				linea = archivo.readline().strip().split(",")
				tupla = (int(linea[0]), int(linea[1]))
				TE.append(tupla)

			for i in range(longitud):
				linea = archivo.readline()
				S.append((int(linea)))
			return TE, S

