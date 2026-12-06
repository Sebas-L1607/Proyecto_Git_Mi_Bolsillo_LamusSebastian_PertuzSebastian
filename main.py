import registrar  
import listar  
import total 

def mostrar_menu():  # Presenta las opciones disponibles.
    print("\n==========================================") 
    print("   MIBOLSILLO - FONDO DE EMPLEADOS UNIDOS")  
    print("==========================================") 
    print("1. Registrar gasto")  
    print("2. Listar gastos")  
    print("3. Ver total gastado")  
    print("4. Salir") 
    print("==========================================")  

def main():  
    lista_gastos = [] 
    while True: 
        mostrar_menu() 
        opcion = input("Seleccione una opción: ").strip() 
        if opcion == "1": 
            registrar.registrar_gasto(lista_gastos)  
        elif opcion == "2": 
            listar.listar_gastos(lista_gastos) 
        elif opcion == "3": 
            total.mostrar_total(lista_gastos) 
        elif opcion == "4":  
            print("Gracias por usar MiBolsillo.")  
            break  
        else:  
            print("Opción inválida. Elige un número del 1 al 4.") 

main ()
