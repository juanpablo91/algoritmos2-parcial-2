"""
Ejercicio A: Elabore un programa que capture un numero entero de 5 dígitos y 
forme una lista simplemente ligada con cada digito del numero leído.
"""

from utils import is_five_digit_numbers, extract_digits
from lista_simple import linked_list


def ejercicio_a():
    """
    Ejecuta el ejercicio A:
    1. Solicita un número de 5 dígitos
    2. Crea una lista simplemente ligada con cada dígito
    3. Imprime la lista creada
    """

    # 1. Solicita el número entero de 5 dígitos al usuario
    print("-"*70)
    print("Ejercicio A".center(70))
    print("Formar una lista simplemente ligada con cada dígito del número leído.")
    print("-"*70)

    print("\nPor favor, ingrese un número entero de 5 dígitos:")
    print("-"*70)
    is_num = None
    while is_num is None:
        try:
            number = input("ingrese el numero de 5 digitos: ").strip()
            is_num = is_five_digit_numbers(number)
            if is_num is None:
                print("Entrada no válida. Por favor, ingrese un número entero de 4 dígitos.")
        except ValueError:
            print("Entrada no válida. Por favor, ingrese un número entero de 5 dígitos.")

#Extraemos los digitos del numero ingresado
    digits = extract_digits(number)
    list = linked_list()
    
#Llenar la lista con los digitos extraidos
    for digit in digits:
        list.insert_to_end(digit)

#Mostrar informacion adicional sobre la lista creada
    print("-"*70)
    print(f"\nNúmero ingresado: {number}")
    print("Información adicional:")
    print(f"    - Digitos extraidos: {digits}")
    print(f"    - Longitud de la lista: {list.get_length()}")

#Imprime la lista creada
    print("-"*70)
    print("\nLa lista simplemente ligada creada es:")
    list.print_list()
    
    return list
