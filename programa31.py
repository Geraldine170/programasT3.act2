#Programa 1: Contar pares e impares
def contar_pares_impares(lista):
    pares = 0
    impares = 0
    
    for numero in lista:
        if numero % 2 == 0:
            pares += 1
        else:
            impares += 1
            
    return pares, impares

# Ejemplo de uso
if __name__ == "__main__":
    numeros = [12, 7, 22, 5, 8, 19, 30]
    pares, impares = contar_pares_impares(numeros)
    
    print("--- 1. Contar pares e impares ---")
    print(f"Lista de elementos: {numeros}")
    print(f"Cantidad de pares: {pares}")
    print(f"Cantidad de impares: {impares}")