x = int(input("Escribe un numero para su tabla de multiplicar: "))
tem = ""

for i in range(1, 11):
    multi = x * i
    tem+=str(x)+" x "+str(i)+" = "+str(multi)+"\n"

print(tem)