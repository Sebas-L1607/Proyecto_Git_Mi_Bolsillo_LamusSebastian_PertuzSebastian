ARCHIVO_GASTOS = "gastos.txt"  

def cargar_gastos():  
    gastos = [] 
    try:
        with open(ARCHIVO_GASTOS, "r", encoding="utf-8") as archivo: 
            for linea in archivo:  
                if not linea.strip():
                    continue 
                descripcion, categoria, monto = linea.rstrip("\n").split(";")  
                valor = float(monto)
                if not 0 < valor < float("inf"): 
                    raise ValueError("Monto inválido en gastos.txt.")  
                gastos.append({"descripcion": descripcion, "categoria": categoria, "valor": valor}) 
    except FileNotFoundError:  
        return gastos 
    return gastos

def pedir_valor():  
    while True:  
        entrada = input("Valor (usa punto para los decimales): ").strip()  
        try:  
            valor = float(entrada)  
        except ValueError:  
            print("Ingresa un valor numérico.")  
            continue  
        if 0 < valor < float("inf"): 
            return valor  
        print("El valor debe ser un número finito mayor que cero.")

def registrar_gasto(gastos): 
    descripcion = input("Descripción: ").strip()  
    categoria = input("Categoría: ").strip()  
    if not descripcion or not categoria or ";" in descripcion or ";" in categoria:  
        print("Escribe una descripción y una categoría sin punto y coma.")  
        return  
    valor = pedir_valor()
    gasto = {  
        "descripcion": descripcion,  
        "categoria": categoria, 
        "valor": valor,  
    } 
    try: 
        with open(ARCHIVO_GASTOS, "a", encoding="utf-8") as archivo: 
            archivo.write(f"{descripcion};{categoria};{valor}\n") 
    except OSError:  
        print("No se pudo guardar el gasto en gastos.txt.")  
        return  
    gastos.append(gasto)  
    print(f'Gasto "{descripcion}" registrado correctamente.')