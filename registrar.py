ARCHIVO_GASTOS = "gastos.txt"  

def cargar_gastos():  
    gastos = [] 
    try:
        with open(ARCHIVO_GASTOS, "r", encoding="utf-8") as archivo: 
            for linea in archivo:  
                if not linea.strip():
                    continue 
                descripcion, categoria, monto = linea.rstrip("\n").split(";")  
                if not 0 < valor < float("inf"): 
                    raise ValueError("Monto inválido en gastos.txt.")  
                gastos.append({"descripcion": descripcion, "categoria": categoria, "valor": valor}) 
    except FileNotFoundError:  
        return gastos 
    return gastos

def registrar_gasto(gastos): 
    descripcion = input("Descripción: ").strip()  
    categoria = input("Categoría: ").strip()  
    if not descripcion or not categoria or ";" in descripcion or ";" in categoria:  
        print("Escribe una descripción y una categoría sin punto y coma.")  
        return  
    valor = float(input("Valor: ")) 
    gasto = {  
        "descripcion": descripcion,  
        "categoria": categoria, 
        "valor": valor,  
    } 
    
    gastos.append(gasto)  
    print(f'Gasto "{descripcion}" registrado correctamente.')