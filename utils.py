#validar si el numero es un numero de 5 digitos
def is_five_digit_numbers(num):
    try:
        num = int(num)
        if 10000 <= num <= 99999:
            return True
        else:
            return None
    except ValueError:
        return None
    
def extract_digits(num):
    return [int(d) for d in str(num)]  #un list comprehension para extraer los digitos de un numero y convertirlos a enteros



def is_perfect(num):
    if num < 2:
        return False
    suma_divisores = 0
    for i in range(1, num):
        if num % i == 0:
            suma_divisores += i
    return suma_divisores == num

# valida si el numero es un entero positivo para el ejercicio B
def is_positive_integer(num):
    try:
        num = int(num)
        if num > 0:
            return True
        else:
            return None
    except ValueError:
        return None