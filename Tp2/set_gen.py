import itertools
import string
import random

# - CRECE PARAMETRO TEXTO
# - CRECE CANTIDAD PALABRAS
# - CRECE LONGITUD PALABRAS
# - COMBINACIONES
#
# - palabras iguales
# - palabras todas distintas
# - una palabra dentro de la otra
# - no anda

N_BASE = 1000
M_BASE = 100
L_BASE = 10
N_PROPORCION = 1
M_PROPORCION = 10
L_PROPORCION = 100

class SetGen:
    def generar_palabras_distintas(self, m, l):
        alfabeto = string.ascii_lowercase  # 'abcdefghijklmnopqrstuvwxyz'
        palabras = []

        for longitud in range(l, 0, -1):
            for p in itertools.product(alfabeto, repeat=longitud):
                palabras.append(''.join(p))
                if len(palabras) >= m:
                    return palabras[:m]

        return palabras[:m]

    def generar_palabras_dentro_de_otra(self, m, l):
        base = "abcdefghijklmnopqrstuvwxyz"  # Para generar la base de las palabras
        palabras = []

        # Generar una palabra de longitud l
        palabra_larga = ''.join(random.choices(base, k=l))
        palabras.append(palabra_larga)

        # Generar palabras más pequeñas que están dentro de la palabra larga
        for _ in range(m - 1):
            longitud_palabra = random.randint(1, l - 1)  # Longitud menor a l
            palabra = ''.join(random.choices(base, k=longitud_palabra))
            palabras.append(palabra)

        return palabras[:m]

    def generar_texto_con_palabras(self, palabras, n):
        texto = ""

        while len(texto) < n:
            texto += random.choice(palabras)

        return texto[:n]

    def generar_set_palabras_iguales_n(self, k):
        texto = "a" * (k // N_PROPORCION)
        palabras = ["a" * L_BASE for _ in range(M_BASE)]

        return texto, palabras

    def generar_set_palabras_iguales_m(self, k):
        texto = "a" * N_BASE
        palabras = ["a" * L_BASE for _ in range(k // M_PROPORCION)]

        return texto, palabras

    def generar_set_palabras_iguales_l(self, k):
        texto = "a" * N_BASE
        palabras = ["a" * (k // L_PROPORCION) for _ in range(M_BASE)]

        return texto, palabras

    def generar_set_palabras_iguales_nm(self, k):
        texto = "a" * (k // N_PROPORCION)
        palabras = ["a" * L_BASE for _ in range(k // M_PROPORCION)]

        return texto, palabras

    def generar_set_palabras_iguales_nl(self, k):
        texto = "a" * (k // N_PROPORCION)
        palabras = ["a" * (k // L_PROPORCION) for _ in range(M_BASE)]

        return texto, palabras

    def generar_set_palabras_iguales_ml(self, k):
        texto = "a" * N_BASE
        palabras = ["a" * (k // L_PROPORCION) for _ in range(k // M_PROPORCION)]

        return texto, palabras

    def generar_set_palabras_iguales_nml(self, k):
        texto = "a" * (k // N_PROPORCION)
        palabras = ["a" * (k // L_PROPORCION) for _ in range(k // M_PROPORCION)]

        return texto, palabras

    def generar_set_palabras_distintas_n(self, k):
        palabras = self.generar_palabras_distintas(M_BASE, L_BASE)
        texto = self.generar_texto_con_palabras(palabras, k // N_PROPORCION)

        return texto, palabras

    def generar_set_palabras_distintas_m(self, k):
        palabras = self.generar_palabras_distintas(k // M_PROPORCION, L_BASE)
        texto = self.generar_texto_con_palabras(palabras, N_BASE)

        return texto, palabras

    def generar_set_palabras_distintas_l(self, k):
        palabras = self.generar_palabras_distintas(M_BASE, k // L_PROPORCION)
        texto = self.generar_texto_con_palabras(palabras, N_BASE)

        return texto, palabras

    def generar_set_palabras_distintas_nm(self, k):
        palabras = self.generar_palabras_distintas(k // M_PROPORCION, L_BASE)
        texto = self.generar_texto_con_palabras(palabras, k // N_PROPORCION)

        return texto, palabras

    def generar_set_palabras_distintas_nl(self, k):
        palabras = self.generar_palabras_distintas(M_BASE, k // L_PROPORCION)
        texto = self.generar_texto_con_palabras(palabras, k // N_PROPORCION)

        return texto, palabras

    def generar_set_palabras_distintas_ml(self, k):
        palabras = self.generar_palabras_distintas(k // M_PROPORCION, k // L_PROPORCION)
        texto = self.generar_texto_con_palabras(palabras, N_BASE)

        return texto, palabras

    def generar_set_palabras_distintas_nml(self, k):
        palabras = self.generar_palabras_distintas(k // M_PROPORCION, k // L_PROPORCION)
        texto = self.generar_texto_con_palabras(palabras, k // N_PROPORCION)

        return texto, palabras

    def generar_set_palabras_dentro_n(self, k):
        palabras = self.generar_palabras_dentro_de_otra(M_BASE, L_BASE)
        texto = self.generar_texto_con_palabras(palabras, k // N_PROPORCION)

        return texto, palabras

    def generar_set_palabras_dentro_m(self, k):
        palabras = self.generar_palabras_dentro_de_otra(k // M_PROPORCION, L_BASE)
        texto = self.generar_texto_con_palabras(palabras, N_BASE)

        return texto, palabras

    def generar_set_palabras_dentro_l(self, k):
        palabras = self.generar_palabras_dentro_de_otra(M_BASE, k // L_PROPORCION)
        texto = self.generar_texto_con_palabras(palabras, N_BASE)

        return texto, palabras

    def generar_set_palabras_dentro_nm(self, k):
        palabras = self.generar_palabras_dentro_de_otra(k // M_PROPORCION, L_BASE)
        texto = self.generar_texto_con_palabras(palabras, k // N_PROPORCION)

        return texto, palabras

    def generar_set_palabras_dentro_nl(self, k):
        palabras = self.generar_palabras_dentro_de_otra(M_BASE, k // L_PROPORCION)
        texto = self.generar_texto_con_palabras(palabras, k // N_PROPORCION)

        return texto, palabras

    def generar_set_palabras_dentro_ml(self, k):
        palabras = self.generar_palabras_dentro_de_otra(k // M_PROPORCION, k // L_PROPORCION)
        texto = self.generar_texto_con_palabras(palabras, N_BASE)

        return texto, palabras

    def generar_set_palabras_dentro_nml(self, k):
        palabras = self.generar_palabras_dentro_de_otra(k // M_PROPORCION, k // L_PROPORCION)
        texto = self.generar_texto_con_palabras(palabras, k // N_PROPORCION)

        return texto, palabras

    def generar_set_no_anda_n(self, k):
        texto = "a" * (k // N_PROPORCION)
        palabras = ["b" * L_BASE for _ in range(M_BASE)]

        return texto, palabras

    def generar_set_no_anda_m(self, k):
        texto = "a" * N_BASE
        palabras = ["b" * L_BASE for _ in range(k // M_PROPORCION)]

        return texto, palabras

    def generar_set_no_anda_l(self, k):
        texto = "a" * N_BASE
        palabras = ["b" * (k // L_PROPORCION) for _ in range(M_BASE)]

        return texto, palabras

    def generar_set_no_anda_nm(self, k):
        texto = "a" * (k // N_PROPORCION)
        palabras = ["b" * L_BASE for _ in range(k // M_PROPORCION)]

        return texto, palabras

    def generar_set_no_anda_nl(self, k):
        texto = "a" * (k // N_PROPORCION)
        palabras = ["b" * (k // L_PROPORCION) for _ in range(M_BASE)]

        return texto, palabras

    def generar_set_no_anda_ml(self, k):
        texto = "a" * (k // N_PROPORCION)
        palabras = ["b" * L_BASE for _ in range(k // M_PROPORCION)]

        return texto, palabras

    def generar_set_no_anda_nml(self, k):
        texto = "a" * (k // N_PROPORCION)
        palabras = ["b" * (k // L_PROPORCION) for _ in range(k // M_PROPORCION)]

        return texto, palabras