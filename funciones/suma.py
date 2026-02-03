def leerDatos():
    # Pedimos los datos al usuario
    a = float(input("Ingrese el primer número: "))
    b = float(input("Ingrese el segundo número: "))
    return a,b

# Definimos la función
def sumar(numero1, numero2):
    resultado = numero1 + numero2
    return resultado

def mostrarResultado(suma):
    # Mostramos el resultado
    print("La suma es:", suma)