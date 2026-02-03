from funciones.suma import leerDatos,sumar,mostrarResultado
def main():
    # Llamamos a la función
    a,b = leerDatos()
    suma = sumar(a, b)
    mostrarResultado(suma)

if __name__=="__main__":
    main()

