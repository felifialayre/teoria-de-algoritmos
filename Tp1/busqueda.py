def buscando_rata(TE, S):
	TE = sorted(TE, key = lambda te: te[0] + te[1], reverse = False) #0(n*logn) ordenado por tiempo de fin
	asignados = set()
	resultado = []

	for si in S:
		colocado = False
		i = 0

		while not colocado and i < len(TE):

			if TE[i] not in asignados: 
				if si > TE[i][0] + TE[i][1]: #la transaccion no puede ser asignada
					return []
			if si >= TE[i][0] - TE[i][1]: #transaccion compatible
				resultado.append((si,TE[i]))
				asignados.add(TE[i])
				colocado = True
			i += 1
   
		if not colocado:
			return []
	return resultado

def recibe_formatea(ruta):
    archivo = open(ruta, "r")
    longitud = archivo.readline()
    TE = []
    S = []
    for i in range(longitud):
        linea = archivo.readline().split(",")
        tupla = (int(linea[0], int(linea[1])))
        TE.append(tupla)
        
    for i in range(longitud):
        linea = archivo.readline()
        S.append((int(linea)))
    return TE, S

