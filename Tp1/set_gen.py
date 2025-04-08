import random

class SetGen:
    def generar_set_peor_caso_anda(self, n, seed=None):
        if seed is not None:
            random.seed(seed)

        TE = []
        sospechoso = []

        for i in range(n):
            t = n * 100
            e = n * 10 + i * 10
            TE.append((t, e))

        for i in range(n):
            s = TE[i][0] - TE[i][1]
            sospechoso.append(s)

        sospechoso.sort()
        return TE, sospechoso

    def generar_set_peor_caso_no_anda(self, n, seed=None):
        if seed is not None:
            random.seed(seed)

        TE = []
        sospechoso = []

        for i in range(n - 1):
            t = n * 100
            e = n * 10 + i * 10
            TE.append((t, e))

        for i in range(n - 1):
            s = TE[i][0] - TE[i][1]
            sospechoso.append(s)

        TE.append((10000000, 0))
        sospechoso.append(10000001)
        sospechoso.sort()
        return TE, sospechoso

    def generar_set_mejor_caso_anda(self, n, seed=None):  # s y t iguales
        if seed is not None:
            random.seed(seed)

        TE = []
        sospechoso = []

        for i in range(n):
            t = n * 100 + i * 10
            e = 0
            s = n * 100 + i * 10

            sospechoso.append(s)
            TE.append((t, e))

        sospechoso.sort()
        return TE, sospechoso

    def generar_set_mejor_caso_no_anda(self, n, seed=None):
        if seed is not None:
            random.seed(seed)

        TE = []
        sospechoso = []

        for i in range(n):
            t = n * 100 + i * 10 + 1
            e = 0
            s = n * 100 + i * 10

            sospechoso.append(s)
            TE.append((t, e))

        sospechoso.sort()
        return TE, sospechoso

    def generar_set_tini_iguales(self, n, seed=None):
        if seed is not None:
            random.seed(seed)

        TE = []
        sospechoso = []

        for i in range(n):
            e = random.randint(1, 10 * n)
            t = 100 * n + e
            s = random.randint(t - e, t + e)

            sospechoso.append(s)
            TE.append((t,e))

        sospechoso.sort()
        return TE, sospechoso

    def generar_set_tfin_iguales(self, n, seed=None):
        if seed is not None:
            random.seed(seed)

        TE = []
        sospechoso = []

        for i in range(n):
            e = random.randint(1, 10 * n)
            t = 100 * n - e
            s = random.randint(t - e, t + e)

            sospechoso.append(s)
            TE.append((t,e))

        sospechoso.sort()
        return TE, sospechoso

    def generar_set_intervalos_iguales(self, n, seed=None):
        if seed is not None:
            random.seed(seed)

        TE = []
        sospechoso = []

        for i in range(n):
            t = n * 100
            e = n * 10
            s = random.randint(t - e, t + e)

            sospechoso.append(s)
            TE.append((t,e))

        sospechoso.sort()
        return TE, sospechoso

    def generar_set_random(self, n, seed=None):
        if seed is not None:
            random.seed(seed)

        TE = []
        sospechoso = []

        for i in range(n):
            t = random.randint(1, n * 100)
            e = random.randint(1, n * 10)
            s = random.randint(1, n * 100)

            sospechoso.append(s)
            TE.append((t,e))

        sospechoso.sort()
        return TE, sospechoso

    def generar_set_es_culpable_promedio(self, n, seed=None):
        if seed is not None:
            random.seed(seed)

        TE = []
        sospechoso = []

        for i in range(n):
            t = random.randint(1, n * 100)
            e = random.randint(1, n * 10)
            s = random.randint(t - e, t + e)

            sospechoso.append(s)
            TE.append((t,e))

        sospechoso.sort()
        return TE, sospechoso
