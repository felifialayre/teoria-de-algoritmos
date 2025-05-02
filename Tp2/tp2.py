from descifrado import Descifrado
import sys

def main():
    if len(sys.argv) < 2:
        print("Error")
        return

    instancia = Descifrado()
    ruta = sys.argv[1]
    instancia.set_diccionario(ruta)

    for linea in sys.stdin:
        linea = linea.strip()
        resultado = instancia.descifrar(linea)
        print(resultado)


if __name__ == "__main__":
    main()