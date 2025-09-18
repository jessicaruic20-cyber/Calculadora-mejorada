def main():
  print("Hello learners!")

if __name__=="__main__":
  main()
  def addmultiplenumbers(numbers):
    """Suma todos los números de la lista."""
    return sum(numbers)

def multiplymultiplenumbers(numbers):
    """Multiplica cada número con el siguiente consecutivamente."""
    if not numbers:
        return 0
    result = 1
    for num in numbers:
        result *= num
    return result

def isiteven(num):
    """Devuelve True si el número es par y entero, False en caso contrario."""
    return isinstance(num, int) and num % 2 == 0

def isitaninteger(num):
    """Devuelve True si el número es un entero, False en caso contrario."""
    return isinstance(num, int)

def main():
    print("Hello learners!")
    print("\n--- Pruebas ---")

    # Pruebas para addmultiplenumbers
    print("Suma:", addmultiplenumbers([1, 2, 3, 4]))  # 10

    # Pruebas para multiplymultiplenumbers
    print("Multiplicación:", multiplymultiplenumbers([1, 2, 3, 4]))  # 24

    # Pruebas para isiteven
    print("¿Es par (4)?", isiteven(4))   # True
    print("¿Es par (3)?", isiteven(3))   # False
    print("¿Es par (3.0)?", isiteven(3.0))  # False

    # Pruebas para isitaninteger
    print("¿Es entero (5)?", isitaninteger(5))      # True
    print("¿Es entero (5.0)?", isitaninteger(5.0))  # False
    print("¿Es entero ('5')?", isitaninteger('5'))  # False

if __name__ == "__main__":
    main()
