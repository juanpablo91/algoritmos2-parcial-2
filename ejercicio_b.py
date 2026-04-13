from lista_doble import node_double, linked_list_double
from utils import is_prime, is_positive_integer

"""
Ejercicio B: Leer N números enteros y formar una lista doblemente
ligada con aquellos números que sean primos.
"""

def ejercicio_b():
    """
    Ejecuta el ejercicio B:
    1. Solicita N (cantidad de números)
    2. Solicita N números enteros
    3. Crea una lista doblemente ligada con los números primos
    4. Imprime la lista creada
    """
    # Implementación del ejercicio B
    print("-"*70)
    print("Ejercicio B".center(70))
    print("Formar una lista doblemente ligada con aquellos números que sean primos.")
    print("-"*70)

    # 1. Solicita N (cantidad de números)
    print("-"*70)
    N = None
    while N is None:
        N_input = input("Ingrese un número entero positivo para N: ").strip()
        N = is_positive_integer(N_input)
        if N is None:
            print("Entrada no válida. Por favor, ingrese un número entero positivo para N.")
        

# 2. Solicita N números enteros
    print(f"\nPor favor, ingrese {N} números enteros:")
    print("-"*70)
    numbers = []
    for i in range(1, int(N_input)+1):
        num = None
        while num is None:
            try:
                num_input = input(f"Ingrese el número {i}: ").strip()
                num = int(num_input)
                numbers.append(num)
            except ValueError:
                print("Entrada no válida. Por favor, ingrese un número entero.")

# 3. Crea una lista doblemente ligada con los números primos ( validar antes que sean primos)
    prime_numbers=[]
    for num in numbers:
        if is_prime(num):
            prime_numbers.append(num)

    # 3.1 Crear la lista doblemente ligada con los números primos
    double_list = linked_list_double()
    for prime in prime_numbers:
        double_list.insert_to_end(prime)

# 3.2 Mostrar información adicional sobre la lista creada
    print("-"*70)
    print(f"\nNúmeros ingresados: {numbers}")
    if not prime_numbers:
        print("No se encontraron números primos entre los ingresados.")
    print("Información adicional:")
    print(f"    - Números primos extraídos: {prime_numbers}")
    print(f"    - Longitud de la lista doblemente ligada: {double_list.get_length()}")

# 4. Imprime la lista creada
    print("-"*70)
    print("\nLa lista doblemente ligada con los números primos es:")
    double_list.print_list()
    return double_list




