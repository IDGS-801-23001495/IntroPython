def suma(a,b):
    return a+b

def resta(a,b):
    return a-b

def multi(a,b):
    return a*b

def divi(a,b):
    return a/b

def main(): 
    num1=int(input("ingresa el primer numero\n"))
    num2=int(input("ingresa el segundo numero\n"))
    eleccion=int(input("selecciona la opcion: \n1-sumar \n2-restar \n3-multiplicar \n4-dividir \n5-salir\n"))

    match eleccion:
        case 1:
            resultado = suma(num1, num2)
            print(f"Resultado de la suma: {resultado}")
        case 2:
            resultado = resta(num1, num2)
            print(f"Resultado de la resta: {resultado}")
        case 3:
            resultado = multi(num1, num2)
            print(f"Resultado multiplicacion: {resultado}")
        case 4:
            resultado = divi(num1, num2)
            print(f"Resultado de la division: {resultado}")
        case 5:
            print("Saliendo.......")
        case _:
            print("Opción no válida")

if __name__ == "__main__":
    main()