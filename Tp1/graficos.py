import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
import time
import os
import matplotlib.pyplot as plt
import numpy as np
from set_gen import SetGen
from busqueda import Busqueda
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
def args_peor_caso_anda(n): return set_gen.generar_set_peor_caso_anda(n)
def args_peor_caso_no_anda(n): return set_gen.generar_set_peor_caso_no_anda(n)
def args_mejor_caso_anda(n): return set_gen.generar_set_mejor_caso_anda(n)
def args_mejor_caso_no_anda(n): return set_gen.generar_set_mejor_caso_no_anda(n)
def args_tini_iguales(n): return set_gen.generar_set_tini_iguales(n)
def args_tfin_iguales(n): return set_gen.generar_set_tfin_iguales(n)
def args_intervalos_iguales(n): return set_gen.generar_set_intervalos_iguales(n)
def args_random(n): return set_gen.generar_set_random(n)
def args_es_culpable_prom(n): return set_gen.generar_set_es_culpable_promedio(n)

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


def graficar(caso):
    busqueda = Busqueda()

    x = np.linspace(100, 30000, 80).astype(int)

    # Elegir función de generación de argumentos
    generadores = {
        0: args_peor_caso_anda,
        1: args_peor_caso_no_anda,
        2: args_mejor_caso_anda,
        3: args_mejor_caso_no_anda,
        4: args_tini_iguales,
        5: args_tfin_iguales,
        6: args_intervalos_iguales,
        7: args_random,
        8: args_es_culpable_prom,
    }

    if caso not in generadores:
        print("Caso inválido.")
        return

    get_args = generadores[caso]
    results = time_algorithm(busqueda.buscando_rata, x, get_args)

    f_n2 = lambda y, c1, c2: c1 * y ** 2 + c2
    c_n2, _ = curve_fit(f_n2, x, [results[n] for n in x])



    ax: plt.Axes
    fig, ax = plt.subplots()
    ax.plot(x, [results[n] for n in x], label="Medición")
    ax.plot(x, [f_n2(n, c_n2[0], c_n2[1]) for n in x], 'g--', label="Ajuste $n^2$")

    if caso == 3 or caso == 6 or caso == 7:
        if caso == 6:
            f_n = lambda x, c1, c2: c1 * x + c2
            c_n, _ = curve_fit(f_n, x, [results[n] for n in x])
            ax.plot(x, [f_n(n, c_n[0], c_n[1]) for n in x], 'y--', label="Ajuste $n$")
        f_nlogn = lambda x, c1, c2: c1 * x * np.log(x) + c2
        c_nlogn, _ = curve_fit(f_nlogn, x, [results[n] for n in x])
        ax.plot(x, [f_nlogn(n, c_nlogn[0], c_nlogn[1]) for n in x], 'r--', label="Ajuste $nlog(n)$")

    ax.set_title('Tiempo de ejecución de rata')
    ax.set_xlabel('Tamaño del array')
    ax.set_ylabel('Tiempo de ejecución (s)')
    ax.legend()
    plt.show()

    with open("coeficientes.txt", "a") as archivo_coeficientes:
        archivo_coeficientes.write(f"a: {c_n2[0]}, b: {c_n2[1]}, caso: {caso} \n")

    errors_n2 = [np.abs(c_n2[0] * n ** 2 + c_n2[1] - results[n]) for n in x]

    ax: plt.Axes
    fig, ax = plt.subplots()
    ax.plot(x, errors_n2, label="Error de ajuste $n^2$")

    if caso == 3 or caso == 6 or caso == 7:
        if caso == 6:
            errors_n = [np.abs(c_n[0] * n + c_n[1] - results[n]) for n in x]
            ax.plot(x, errors_n, label="Error de ajuste $n$")
        errors_nlogn = [np.abs(c_nlogn[0] * n * np.log(n) + c_nlogn[1] - results[n]) for n in x]
        ax.plot(x, errors_nlogn, label="Error de ajuste $nlogn$")

    ax.set_title('Error de ajuste')
    ax.set_xlabel('Tamaño del array')
    ax.set_ylabel('Error absoluto (s)')
    ax.legend()
    plt.show()

def main():
    if len(sys.argv) < 2:
        print("Error")
        return

    graficar(int(sys.argv[1]))


if __name__ == "__main__":
    main()

