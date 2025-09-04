def calcular_ingresos(cant):
    ingresos=[]
    for i in range(cant):
        ingresos.append(float(input(f"ingresos {i+1}:")))
    return sum.(ingresos)

def calcular_egresos(cant):
    egresos=[]
    for i in range(cant):
        egresos.append(float(input(f"egresos {i+1}:")))
    return sum.(egresos)

def saldo_final(total_ingresos, total_egresos):
    return total_ingresos - total_egresos


n=int(input("cuantos ingresos desea registrar? "))
    total_ingresos = calcular_ingresos(n)

m=int(input("cuantos egresos desea registrar? "))
    total_egresos = calcular_egresos(m)

saldo = saldo_final(total_ingresos, total_egresos)

print("\n=== Resumen Contable ===")
print(f"Ingresos totales:", {total_ingresos})
print(f"egresos totales:", {total_egresos})
print(f"saldo total:", {saldo})