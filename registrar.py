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