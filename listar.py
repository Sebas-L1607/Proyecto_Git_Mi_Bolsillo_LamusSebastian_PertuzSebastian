def listar_gastos(gastos):  
    print("Listado en desarrollo.")
    
def formatear_valor(valor):
    entero, _, decimales = format(valor, ",.2f").partition(".")  
    entero = entero.replace(",", ".")  # Usa punto como separador de miles.
    decimales = decimales.rstrip("0")  
    if decimales:  
        return f"${entero},{decimales}"  
    return f"${entero}"  