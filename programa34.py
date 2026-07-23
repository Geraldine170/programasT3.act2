#Programa 4: Invertir elementos
def invertir_lista(lista):
    lista_invertida = []
    for i in range(len(lista) - 1, -1, -1):
        lista_invertida.append(lista[i])
    return lista_invertida

# Ejemplo de uso
if __name__ == "__main__":
    elementos = [1, 2, 3, 4, 5]
    resultado = invertir_lista(elementos)
    
    print("--- 4. Invertir elementos ---")
    print(f"Lista original: {elementos}")
    print(f"Lista invertida: {resultado}")