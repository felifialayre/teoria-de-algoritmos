from concurrent.futures import ProcessPoolExecutor, as_completed
import time
import os
import matplotlib.pyplot as plt
import numpy as np
from set_gen import SetGen
from clustering import clustering_bt
from clustering import clustering_pl
from scipy.optimize import curve_fit

# Este parámetro controla cuantas veces se ejecuta el algoritmo para cada
# tamaño. Esto es conveniente para reducir el error estadístico en la medición
# de tiempos. Al finalizar las ejecuciones, se promedian los tiempos obtenidos
RUNS_PER_SIZE = 10

# Ajustar este valor si se quiere usar más de un proceso para medir los tiempos
# de ejecución, o None para usar todos los procesadores disponibles. Si se usan
# varios procesos, tener cuidado con el uso de memoria del sistema.
MAX_WORKERS = max(1, (os.cpu_count() or 0) // 4)

set_gen = SetGen()

# Definir funciones globales para generar argumentos
def generar_completo_crece_V(n): return set_gen.generar_completo_crece_V(n)
def generar_completo_crece_K(n): return set_gen.generar_completo_crece_K(n)
def generar_completo_crece_V_K(n): return set_gen.generar_completo_crece_V_K(n)
def generar_cliques_crece_V(n): return set_gen.generar_cliques_crece_V(n)
def generar_cliques_crece_K(n): return set_gen.generar_cliques_crece_K(n)
def generar_cliques_crece_V_K(n): return set_gen.generar_cliques_crece_V_K(n)
def generar_lista_crece_V(n): return set_gen.generar_lista_crece_V(n)
def generar_lista_crece_K(n): return set_gen.generar_lista_crece_K(n)
def generar_lista_crece_V_K(n): return set_gen.generar_lista_crece_V_K(n)


def _time_run(algorithm, *args):
    start = time.time()
    algorithm(*args)
    return time.time() - start

def time_algorithm(algorithm, sizes, get_args):
    futures = {}
    total_times = {i: 0 for i in sizes}

    # Usa un ProcessPoolExecutor para ejecutar las mediciones en paralelo
    # (el ThreadPoolExecutor no sirve por el GIL de Python)
    with ProcessPoolExecutor(MAX_WORKERS) as p:
        for i in sizes:
            for _ in range(RUNS_PER_SIZE):
                futures[p.submit(_time_run, algorithm, *get_args(i))] = i

        for f in as_completed(futures):
            result = f.result()
            i = futures[f]
            total_times[i] += result

    return {s: t / RUNS_PER_SIZE for s, t in total_times.items()}


def graficar_bt(caso):
    x = np.linspace(2, 25, 5).astype(int)

    # Elegir función de generación de argumentos
    generadores = {
        0: generar_completo_crece_V,
        1: generar_completo_crece_K,
        2: generar_completo_crece_V_K,
        3: generar_cliques_crece_V,
        4: generar_cliques_crece_K,
        5: generar_cliques_crece_V_K,
        6: generar_lista_crece_V,
        7: generar_lista_crece_K,
        8: generar_lista_crece_V_K,
    }

    if caso not in generadores:
        print("Caso inválido.")
        return

    nombre_archivo = "caso_" + str(caso) + "_BT.png"
    get_args = generadores[caso]
    results = time_algorithm(clustering_bt, x, get_args)

    f_e = lambda x, a, b: a * np.exp(b * x)
    c_e = curve_fit(f_e, x, [results[n] for n in x], maxfev=10000)

    ax: plt.Axes
    fig, ax = plt.subplots()
    ax.plot(x, [results[n] for n in x], label="Medición")
    ax.plot(x, [f_e(n, *c_e[0]) for n in x], 'b--', label="Ajuste $exp$")

    ax.set_title('Tiempo de ejecución de clustering backtracking')
    ax.set_xlabel('Tamaño de parametros')
    ax.set_ylabel('Tiempo de ejecución (s)')
    ax.legend()
    plt.savefig("mediciones/" + nombre_archivo)

    errors_e = [np.abs(f_e(n, *c_e[0]) - results[n]) for n in x]

    ax: plt.Axes
    fig, ax = plt.subplots()
    ax.plot(x, errors_e, label="Error de ajuste $exp$")

    ax.set_title('Error de ajuste')
    ax.set_xlabel('Tamaño de parametros')
    ax.set_ylabel('Error absoluto (s)')
    ax.legend()

    plt.savefig("mediciones/error_" + nombre_archivo)
    plt.close()

def graficar_pl(caso):
    x = np.linspace(2, 25, 5).astype(int)

    # Elegir función de generación de argumentos
    generadores = {
        0: generar_completo_crece_V,
        1: generar_completo_crece_K,
        2: generar_completo_crece_V_K,
        3: generar_cliques_crece_V,
        4: generar_cliques_crece_K,
        5: generar_cliques_crece_V_K,
        6: generar_lista_crece_V,
        7: generar_lista_crece_K,
        8: generar_lista_crece_V_K,
    }

    if caso not in generadores:
        print("Caso inválido.")
        return

    nombre_archivo = "caso_" + str(caso) + "_PL.png"
    get_args = generadores[caso]
    results = time_algorithm(clustering_pl, x, get_args)

    f_e = lambda x, a, b: a * np.exp(b * x)
    c_e = curve_fit(f_e, x, [results[n] for n in x])

    ax: plt.Axes
    fig, ax = plt.subplots()
    ax.plot(x, [results[n] for n in x], label="Medición")
    ax.plot(x, [f_e(n, *c_e[0]) for n in x], 'b--', label="Ajuste $exp$")

    ax.set_title('Tiempo de ejecución de clustering programacion lineal')
    ax.set_xlabel('Tamaño de parametros')
    ax.set_ylabel('Tiempo de ejecución (s)')
    ax.legend()
    plt.savefig("mediciones/" + nombre_archivo)

    errors_e = [np.abs(f_e(n, *c_e[0]) - results[n]) for n in x]

    ax: plt.Axes
    fig, ax = plt.subplots()
    ax.plot(x, errors_e, label="Error de ajuste $exp$")

    ax.set_title('Error de ajuste')
    ax.set_xlabel('Tamaño de parametros')
    ax.set_ylabel('Error absoluto (s)')
    ax.legend()

    plt.savefig("mediciones/error_" + nombre_archivo)
    plt.close()

def main():
    for i in range(9):
        graficar_bt(i)
        graficar_pl(i)


if __name__ == "__main__":
    main()

