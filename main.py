#Primer proyecto: Calculadora básica en Python

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: No se puede dividir por cero."



print("=== CALCULADORA ===")
print("1. Suma")
print("2. Resta")
print("3. Multiplicación")  
print("4. División")

opcion = input("Seleccione una operación (1-4): ")

num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))

if opcion == '1':
    resultado = sumar(num1, num2)
    print(f"El resultado de la suma es: {resultado}")

elif opcion == '2':
    resultado = restar(num1, num2)
    print(f"El resultado de la resta es: {resultado}")

elif opcion == '3':
    resultado = multiplicar(num1, num2)
    print(f"El resultado de la multiplicación es: {resultado}")

elif opcion == '4':
    resultado = dividir(num1, num2)
    print(f"El resultado de la división es: {resultado}")
else:
    print("Opción no válida. Por favor, seleccione una opción entre 1 y 4.")

#Autor Emerson Lopez