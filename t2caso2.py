def suma_extremos(lista, PrimerV, UltimoV):
    if PrimerV > UltimoV:
        return 0
    if PrimerV == UltimoV or PrimerV == UltimoV + 1: 
        return lista[PrimerV]
    return lista[PrimerV] + lista[UltimoV]


Tamaño = int(input("ingrese cantidad de elementos: "))
lista = []

for i in range(Tamaño):
    elemento = int(input(f"Ingrese el elemento {i + 1}: "))
    lista.append(elemento)

ValorPrimero = int(input("Posicion inicial : ")) - 1
UltimoValor = int(input("Posicion final : ")) - 1

print("Resultado: ", suma_extremos(lista, ValorPrimero, UltimoValor))



