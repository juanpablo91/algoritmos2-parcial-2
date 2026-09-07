from ejercicio_a import ejercicio_a
from ejercicio_b import ejercicio_b

def main_menu():
    #decorador para el menú principal
    print("╔" + "=" * 68 + "╗")
    print("║" + " " * 68 + "║")
    print("║" + "  EJERCICIOS DE LISTAS LIGADAS".center(68) + "║")
    print("║" + " " * 68 + "║")
    print("╚" + "=" * 68 + "╝")
    print("\nBienvenido al menú principal")
    print("1. Ejercicio A")
    print("2. Ejercicio B")
    print("3. Salir")

    return input("Seleccione una opción: ")

# Función principal para ejecutar el programa
def main():
    while True:
        choice = main_menu()
        if choice == "1":
            ejercicio_a() # lista simplemente ligada con cada dígito del número leído
        elif choice == "2":
            ejercicio_b()  # lista doblemente ligada con números perfectos
        elif choice == "3":
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    main()