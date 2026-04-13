#validar si el numero es un numero de 4 digitos
def is_four_digit_numbers(num):
    try:
        num = int(num)
        if 1000 <= num <= 9999:
            return True
        else:
            return None
    except ValueError:
        return None
    
def extract_digits(num):
    return [int(d) for d in str(num)]  #un list comprehension para extraer los digitos de un numero y convertirlos a enteros

def is_prime(num):
    if num < 2: return False
    if num == 2: return True
    if num % 2 == 0: return False
    for i in range(3, int(num**0.5) + 1, 2):
        if num % i == 0:
            return False
    return True

# valida si el numero es un entero positivo
def is_positive_integer(num):
    try:
        num = int(num)
        if num > 0:
            return True
        else:
            return None
    except ValueError:
        return None