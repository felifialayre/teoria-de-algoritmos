


def generar_set_peor_caso_anda(n, seed=None): 
    if seed is not None:
        random.seed(seed)

    TE = []
    sospechoso = []

    for i in range(n):
        e = 10 * (n + i)
        t = 100 * n - e
        s = t - e

        sospechoso.append(s)
        TE.append((t,e))

    sospechoso.sort()
    return TE, sospechoso


def generar_set_mejor_caso_no_anda(n, seed=None): 
    if seed is not None:
        random.seed(seed)

    TE = []
    sospechoso = []

    for i in range(n):
        t = n * 100 + i * 10 + 1
        e = 0
        s = n * 100 + i * 10

        sospechoso.append(s)
        TE.append((t,e))

    sospechoso.sort()
    return TE, sospechoso

def generar_set_mejor_caso_anda(n, seed=None): # s y t iguales
    if seed is not None:
        random.seed(seed)

    TE = []
    sospechoso = []

    for i in range(n):
        t = n * 100 + i * 10
        e = 0
        s = n * 100 + i * 10

        sospechoso.append(s)
        TE.append((t,e))

    sospechoso.sort()
    return TE, sospechoso

def generar_set_intervalos_iguales(n, seed=None):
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

def generar_set_random(n, seed=None):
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

def generar_set_es_culpable_promedio(n, seed=None):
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

#revisar
def generar_set_no_anda(n, seed=None):
    if seed is not None:
        random.seed(seed)

    TE = []
    sospechoso = []

    for i in range(n):
        t = random.randint(1, n * 100)
        e = random.randint(1, n * 10)
        if random.randint(1,n/10) == 1: 
        s = random.randint(t - e, t + e)

        sospechoso.append(s)
        TE.append((t,e))

    sospechoso.sort()
    return TE, sospechoso
