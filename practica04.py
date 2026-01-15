milista = []
pares = []
impares = []

x = 0
while x < 5:
    n = int(input("Ingrese un numero: "))
    milista.append(n)
    x += 1

milista.sort()
print("Lista ordenada:", milista)

ya_vistos = []

for n in milista:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)
    
    cant = milista.count(n)
    if cant > 1 and n not in ya_vistos:
        print("El numero", n, "se repite", cant, "veces")
        ya_vistos.append(n)

print("Pares:", pares)
print("Impares:", impares)