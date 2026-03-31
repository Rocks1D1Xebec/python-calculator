def add(x, y):
    """Suma dos nmeros."""
    return x + y

def subtract(x, y):
    """Resta dos nmeros."""
    return x - y

def multiply(x, y):
    """Multiplica dos nmeros."""
    return x * y

def divide(x, y):
    """Divide dos nmeros."""
    if y == 0:
        raise ValueError("No se puede dividir por cero.")
    return x / y

def main():
    print("--- Calculadora Bsica en Python ---")
    print("Selecciona una operacin:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicacin")
    print("4. Divisin")

    while True:
        choice = input("\nIngresa tu opcin (1/2/3/4) o 'q' para salir: ")

        if choice.lower() == 'q':
            print("Â¡Adis!")
            break

        if choice in ['1', '2', '3', '4']:
            try:
                num1 = float(input("Ingresa el primer nmero: "))
                num2 = float(input("Ingresa el segundo nmero: "))
            except ValueError:
                print("Error: Por favor, ingresa nmeros vlidos.")
                continue

            if choice == '1':
                print(f"{num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"{num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"{num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                try:
                    print(f"{num1} / {num2} = {divide(num1, num2)}")
                except ValueError as e:
                    print(f"Error: {e}")
        else:
            print("Opcin no vlida. Intntalo de nuevo.")

if __name__ == "__main__":
    main()
