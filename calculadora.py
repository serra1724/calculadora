# calculadora.py
# Script para operaciones matemáticas con validación mejorada

def obtener_numero(mensaje):
    """Obtiene un número válido del usuario"""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: ingresa un número válido.")

def calculadora():
    """Función principal que realiza operaciones matemáticas"""
    # Solicita los números al usuario con validación
    numero_1 = obtener_numero("Primer número: ")
    numero_2 = obtener_numero("Segundo número: ")
    
    # Solicita la operación
    operacion = input("Operación (+, -, *, /): ")
    
    # Realiza la operación seleccionada
    if operacion == '+':
        print("Resultado:", numero_1 + numero_2)
    elif operacion == '-':
        print("Resultado:", numero_1 - numero_2)
    elif operacion == '*':
        print("Resultado:", numero_1 * numero_2)
    elif operacion == '/':
        # Valida que no se divida por cero
        if numero_2 != 0:
            print("Resultado:", numero_1 / numero_2)
        else:
            print("Error: no se puede dividir por cero.")
    else:
        print("Operación no válida.")

# Ejecuta la calculadora
if __name__ == "__main__":
    calculadora()
