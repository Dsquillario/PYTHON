def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b != 0:
            return a / b
    else:
            print("error no se puede dividir entre 0")

print("=== Calculos matematicos ===")
print("1. suma")
print("2. resta")
print("3. multiplicar")
print("4. dividir")

    a=float(input("ingrese el primer numero: "))
    b=float(input("ingrese el segundo numero: "))
    suma(a,b)
op=int(input("elija una operacion matematica: "))

if op == 1:
    print("suma: ", suma(a, b))

elif op == 2:
    print("resta: ", resta(a, b))

elif op == 3:
    print("multiplicacion: ", multiplicar(a, b))

elif op == 2:
    print("division: ", dividir(a, b))

else:
    print("opcion no valida")
