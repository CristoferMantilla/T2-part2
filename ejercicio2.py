def suma_recursiva(lista, pi, pf, suma):
    if pi < pf:
        pi = pi + 1
    elif pi > pf:
        pi = pi - 1
    else:
        print(f"resultado = {suma}")
        return
    if pi == pf:
        print(f"resultado = {suma}")
        return

    numero_actual = lista[pi - 1]
    suma = suma + numero_actual

    suma_recursiva(lista, pi, pf, suma)

tamaño = int(input("ingrese el tamaño de la lista: "))

lista = []
for i in range(tamaño):
    valor = int(input(f"ingrese el valor para la posicion {i + 1}: "))
    lista.append(valor)

print(f"\nlista ingresada: {lista}")

pi_usuario = int(input("ingrese posicion inicial PI: "))
pf_usuario = int(input("ingrese posicion final PF: "))

suma_recursiva(lista, pi_usuario, pf_usuario, 0)