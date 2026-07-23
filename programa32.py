#Programa 2: Suma de elementos
def sumar_elementos(lista):
    suma_total = 0
    for numero in lista:
        suma_total += numero
    return suma_total

# Ejemplo de uso
if __name__ == "__main__":
    numeros = [10, 15, 20, 25, 30]
    resultado = sumar_elementos(numeros)
    
    print("--- 2. Suma de elementos ---")
    print(f"Lista de elementos: {numeros}")
    print(f"La suma total es: {resultado}")