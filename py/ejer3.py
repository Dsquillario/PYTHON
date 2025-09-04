import math

def cuadrado(lado):
    area = lado ** 2
    perimetro = 4 * lado
    return area, perimetro

def circulo(radio):
    area = math.pi * (radio ** 2)
    circunferencia = 2 * math.pi * radio
    return area, circunferencia

print("=== operacion geometrica ===")
print("1. cuadrado")
print("2. circulo")

op=int(input("elija una operacion geometrica: "))

if op == 1:
    lado=float(input("ingrese el lado del cuadrado: "))
    area, perimetro = cuadrado(lado)
    print(f"area: ",{area}, "perimetro: ",{perimetro})
elif op == 2:
    radio=float(input("ingrese el radio del cirulo: "))
    area, circunferencia = circulo(radio)
    print(f"area: ",{area},"circunferencia: ",{circunferencia})
else:
    print("opcion no valida")
