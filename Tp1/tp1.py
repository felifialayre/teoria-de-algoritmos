from busqueda import Busqueda
import sys

def main():
    if len(sys.argv) < 2:
        print("Error")
        return

    instancia = Busqueda()
    resultado = instancia.buscar_rata(sys.argv[1])
    
    if resultado:
        for i in range (len(resultado)):
            print(f"{resultado[i][0]} --> {resultado[i][1][0]} ± {resultado[i][1][1]}\n")
    else:
        print("El sospechoso no era el RATÓN")
    return resultado

    
if __name__ == "__main__":
    main()