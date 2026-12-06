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
            archivo.write(f"{descripcion};{categoria};{valor}\n")  .
    except OSError: 
        print("No se pudo guardar el gasto en gastos.txt.")  
        return  
    gastos.append(gasto)  
    print(f'Gasto "{descripcion}" registrado correctamente.')