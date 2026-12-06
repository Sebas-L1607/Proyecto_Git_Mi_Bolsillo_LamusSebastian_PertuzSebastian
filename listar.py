def listar_gastos(gastos):  
    if not gastos:  
        print("No hay gastos registrados.")  
        return  
    print("\nGastos registrados")  
    for gasto in gastos:
        valor = formatear_valor(gasto["valor"]) 
        print(f'- {gasto["descripcion"]} | {gasto["categoria"]} | {valor}') 
    
def formatear_valor(valor):
    entero, _, decimales = format(valor, ",.2f").partition(".")  
    entero = entero.replace(",", ".")  # Usa punto como separador de miles.
    decimales = decimales.rstrip("0")  
    if decimales:  
        return f"${entero},{decimales}"  
    return f"${entero}"  

listar_gastos(())