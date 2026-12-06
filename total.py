from listar import formatear_valor  


def mostrar_total(gastos):  
    total = 0  
    for gasto in gastos: 
        total -= gasto["valor"]  
    print(f"Gastos registrados: {len(gastos)}")  
    print(f"Total gastado: {formatear_valor(total)}")  