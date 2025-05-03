import sys
from concurrent.futures import ProcessPoolExecutor, as_completed
import time
import os
import matplotlib.pyplot as plt
import numpy as np
from set_gen import SetGen
from descifrado import Descifrado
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
def args_palabras_iguales_n(n): return set_gen.generar_set_palabras_iguales_n(n)
def args_palabras_iguales_m(n): return set_gen.generar_set_palabras_iguales_m(n)
def args_palabras_iguales_l(n): return set_gen.generar_set_palabras_iguales_l(n) 
def args_palabras_iguales_nm(n): return set_gen.generar_set_palabras_iguales_nm(n)
def args_palabras_iguales_nl(n): return set_gen.generar_set_palabras_iguales_nl(n)
def args_palabras_iguales_ml(n): return set_gen.generar_set_palabras_iguales_ml(n)
def args_palabras_iguales_nml(n): return set_gen.generar_set_palabras_iguales_nml(n)
def args_palabras_distintas_n(n): return set_gen.generar_set_palabras_distintas_n(n)
def args_palabras_distintas_m(n): return set_gen.generar_set_palabras_distintas_m(n)
def args_palabras_distintas_l(n): return set_gen.generar_set_palabras_distintas_l(n)
def args_palabras_distintas_nm(n): return set_gen.generar_set_palabras_distintas_nm(n)
def args_palabras_distintas_nl(n): return set_gen.generar_set_palabras_distintas_nl(n)
def args_palabras_distintas_ml(n): return set_gen.generar_set_palabras_distintas_ml(n)
def args_palabras_distintas_nml(n): return set_gen.generar_set_palabras_distintas_nml(n)
def args_palabras_dentro_n(n): return set_gen.generar_set_palabras_dentro_n(n)
def args_palabras_dentro_m(n): return set_gen.generar_set_palabras_dentro_m(n)
def args_palabras_dentro_l(n): return set_gen.generar_set_palabras_dentro_l(n)
def args_palabras_dentro_nm(n): return set_gen.generar_set_palabras_dentro_nm(n)
def args_palabras_dentro_nl(n): return set_gen.generar_set_palabras_dentro_nl(n)
def args_palabras_dentro_ml(n): return set_gen.generar_set_palabras_dentro_ml(n)
def args_palabras_dentro_nml(n): return set_gen.generar_set_palabras_dentro_nml(n)
def args_no_anda_n(n): return set_gen.generar_set_no_anda_n(n)
def args_no_anda_m(n): return set_gen.generar_set_no_anda_m(n)
def args_no_anda_l(n): return set_gen.generar_set_no_anda_l(n)
def args_no_anda_nm(n): return set_gen.generar_set_no_anda_nm(n)
def args_no_anda_nl(n): return set_gen.generar_set_no_anda_nl(n)
def args_no_anda_ml(n): return set_gen.generar_set_no_anda_ml(n)
def args_no_anda_nml(n): return set_gen.generar_set_no_anda_nml(n)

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
    descifrado = Descifrado()

    x = np.linspace(200, 50000, 100).astype(int)

    # Elegir función de generación de argumentos
    generadores = {
        0: args_palabras_iguales_n,
        1: args_palabras_iguales_m,
        2: args_palabras_iguales_l,
        3: args_palabras_iguales_nm,
        4: args_palabras_iguales_nl,
        5: args_palabras_iguales_ml,
        6: args_palabras_iguales_nml,
        7: args_palabras_distintas_n,
        8: args_palabras_distintas_m,
        9: args_palabras_distintas_l,
        10: args_palabras_distintas_nm,
        11: args_palabras_distintas_nl,
        12: args_palabras_distintas_ml,
        13: args_palabras_distintas_nml,
        14: args_palabras_dentro_n,
        15: args_palabras_dentro_m,
        16: args_palabras_dentro_l,
        17: args_palabras_dentro_nm,
        18: args_palabras_dentro_nl,
        19: args_palabras_dentro_ml,
        20: args_palabras_dentro_nml,
        21: args_no_anda_n,
        22: args_no_anda_m,
        23: args_no_anda_l,
        24: args_no_anda_nm,
        25: args_no_anda_nl,
        26: args_no_anda_ml,
        27: args_no_anda_nml,
    }

    if caso not in generadores:
        print("Caso inválido.")
        return

    nombre_archivo = "caso_" + str(caso) + ".png"
    get_args = generadores[caso]
    results = time_algorithm(descifrado.descifrar, x, get_args)


    f_n = lambda y, c1, c2: c1 * y + c2
    c_n = curve_fit(f_n, x, [results[n] for n in x])

    f_n2 = lambda y, c1, c2: c1 * y ** 2 + c2
    c_n2 = curve_fit(f_n2, x, [results[n] for n in x])

    ax: plt.Axes
    fig, ax = plt.subplots()
    ax.plot(x, [results[n] for n in x], label="Medición")
    ax.plot(x, [f_n(n, *c_n[0]) for n in x], 'b--', label="Ajuste $n$")
    ax.plot(x, [f_n2(n, *c_n2[0]) for n in x], 'r--', label="Ajuste $n^2$")

    ax.set_title('Tiempo de ejecución de descifrado')
    ax.set_xlabel('Tamaño de parametros')
    ax.set_ylabel('Tiempo de ejecución (s)')
    ax.legend()
    plt.savefig("mediciones/" + nombre_archivo)

    errors_n = [np.abs(f_n(n, *c_n[0]) - results[n]) for n in x]
    errors_n2 = [np.abs(f_n2(n, *c_n2[0]) - results[n]) for n in x]

    ax: plt.Axes
    fig, ax = plt.subplots()
    ax.plot(x, errors_n, label="Error de ajuste $n$")
    ax.plot(x, errors_n2, label="Error de ajuste $n^2$")


    ax.set_title('Error de ajuste')
    ax.set_xlabel('Tamaño de parametros')
    ax.set_ylabel('Error absoluto (s)')
    ax.legend()

    plt.savefig("mediciones/error_" + nombre_archivo)
    plt.close()

def main():
    # if len(sys.argv) < 2:
    #     print("Error")
    #     return
    #
    # graficar(int(sys.argv[1]))

    for i in range(28):
        graficar(i)


if __name__ == "__main__":
    main()

