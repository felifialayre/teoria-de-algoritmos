from concurrent.futures import ProcessPoolExecutor, as_completed
import time
import os
import matplotlib.pyplot as plt
import numpy as np
from set_gen import generar_set_peor_caso_anda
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


def experimento_peor_caso_anda():
    busqueda = Busqueda("no_me_importa.txt")

    x = np.linspace(100, 50000, 500).astype(int)
    results = time_algorithm(busqueda.buscando_rata, x, lambda s: generar_set_peor_caso_anda(s))

    f_n2 = lambda y, c1, c2: c1 * y ** 2 + c2
    c_n2, _ = curve_fit(f_n2, x, [results[n] for n in x])

    ax: plt.Axes
    fig, ax = plt.subplots()
    ax.plot(x, [results[n] for n in x], label="Medición")
    ax.plot(x, [f_n2(n, c_n2[0], c_n2[1]) for n in x], 'g--', label="Ajuste $n^2$")
    ax.set_title('Tiempo de ejecución de rata')
    ax.set_xlabel('Tamaño del array')
    ax.set_ylabel('Tiempo de ejecución (s)')
    ax.legend()
    plt.show()

    errors_n2 = [np.abs(c_n2[0] * n ** 2 + c_n2[1] - results[n]) for n in x]

    print(f"Error cuadrático total para n^2: {np.sum(np.power(errors_n2, 2))}")

    ax: plt.Axes
    fig, ax = plt.subplots()
    ax.plot(x, errors_n2, label="Ajuste $n^2$")
    ax.set_title('Error de ajuste')
    ax.set_xlabel('Tamaño del array')
    ax.set_ylabel('Error absoluto (s)')
    ax.legend()
    plt.show()


if __name__ == "__main__":
    experimento_peor_caso_anda()

