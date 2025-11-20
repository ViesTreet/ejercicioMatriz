from copy import deepcopy

def crear_matriz(tamano_filas, tamano_columnas):
    matriz = []
    for i in range(tamano_filas):
        fila = []
        for j in range(tamano_columnas):
            valor = int(input(f"Ingrese el valor para la posición [{i}][{j}]: "))
            fila.append(valor)
        matriz.append(fila)
    return matriz



def mostrar_matriz(matriz):
    for i in range(len(matriz)):
        fila_str = ""
        for celda in matriz[i]:
                fila_str += f"{celda}  "
        print(fila_str)
    return matriz



def multiplicar(matriz1, matriz2):
    matriz_resultado = []
    for i in range(len(matriz1)):
        fila_resultado = []
        for j in range(len(matriz2[0])):
            suma = 0
            for k in range(len(matriz2)):
                suma += matriz1[i][k] * matriz2[k][j]
            fila_resultado.append(suma)
        matriz_resultado.append(fila_resultado)
    return matriz_resultado


def transpuesta(matriz):
    matriz_transpuesta = []
    for j in range(len(matriz[0])):
        fila_transpuesta = []
        for i in range(len(matriz)):
            fila_transpuesta.append(matriz[i][j])
        matriz_transpuesta.append(fila_transpuesta)      
    return matriz_transpuesta

def inversa(matriz):
    n = len(matriz)
    for fila in matriz:
        if len(fila) != n:
            return "La matriz no es cuadrada, no tiene inversa."

    identidad = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    M = [matriz[i] + identidad[i] for i in range(n)]

    for i in range(n):
        pivote = M[i][i]
        if pivote == 0:
            return "La matriz es singular, no tiene inversa."
        for j in range(2 * n):
            M[i][j] /= pivote
        for k in range(n):
            if k != i:
                factor = M[k][i]
                for j in range(2 * n):
                    M[k][j] -= factor * M[i][j]
    inversa = [fila[n:] for fila in M]
    return inversa



# Programa principal


filas= int(input("Ingrese el número de filas de la matriz: "))
columnas= int(input("Ingrese el número de columnas de la matriz: "))
matriz= crear_matriz(filas, columnas)
mostrar_matriz(matriz)


while True:
    print("--- OPERACIONES CON MATRICES ---")
    print("1. Multiplicar matrices")
    print("2. Obtener matriz transpuesta")
    print("3. Obtener matriz inversa")
    print("0. Salir")
    opcion = input("Seleccione una opción: ")

    match opcion:
        case "1":
            print("Multiplicar matrices")
            columnas2=int(input("ingrese el numero de columnas de la segunda matriz: "))
            print("ingrese los valores de la segunda matriz:")
            matriz2= crear_matriz(columnas, columnas2)
            resultado= multiplicar(matriz, matriz2)
            print("El resultado de la multiplicación es:")
            mostrar_matriz(resultado)

        case "2":
            print("Obtener matriz transpuesta")
            mostrar_matriz(transpuesta(matriz))
     
        case "3":
            print("Obtener matriz inversa")
            if filas==columnas:
                mostrar_matriz(inversa(matriz))
            else:
                print("La matriz tiene que ser cuadrada")
        case "0":
            print("Saliendo del programa.")
            break
        case _:
            print("Opción no válida. Intente de nuevo.")
            print("Saliendo del programa.")
            break