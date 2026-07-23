#Programa 3: Encontrar mayor y menor
def obtener_mayor_menor(lista):
    if not lista:
        return None, None
    
    mayor = lista[0]
    menor = lista[0]
    
    for numero in lista[1:]:
        if numero > mayor:
            mayor = numero
        if numero < menor:
            menor = numero
            
    return mayor, menor

# Ejemplo de uso
if __name__ == "__main__":
    numeros = [45, 12, 89, 3, 67, 24]
    mayor, menor = obtener_mayor_menor(numeros)
    
    print("--- 3. Encontrar mayor y menor ---")
    print(f"Lista de elementos: {numeros}")
    print(f"Número mayor: {mayor}")
    print(f"Número menor: {menor}")