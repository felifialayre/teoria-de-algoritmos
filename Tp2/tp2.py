from descifrado import Descifrado
import sys

def main():
    if len(sys.argv) < 2:
        print("Error")
        return

    instancia = Descifrado()
    ruta = sys.argv[1]
    lineas = sys.stdin
    resultados = instancia.descifrar_textos(lineas ,ruta)
    for resultado in resultados:
        print(resultado)


if __name__ == "__main__":
    main()