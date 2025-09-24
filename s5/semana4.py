def ejer1():
    edad = int(input("ingrese su edad: "))

    if edad < 18: 
        print("Menor de edad.")
    elif edad <=64:
        print("Adulto.")
    else:
        print("Adulto mayor")
def ejer2():
    an = int(input("Ingrese el año: "))

    if (an % 4 == 0 and an % 100 != 0) or an % 400==0:
        print("El año es bisiesto")
    else:
        print("El año no es bisiesto")

    if(an % 2 ==0):
        print("El año es par")
    else: 
        print("El año es impar")
def ejer3():
    monto= float(input("Ingrese monto en soles: "))

    print("\n1. Dolares\n2.Euros")

    print()
    opcion = int(input("Ingrese una opción: "))
    match opcion: 
        case 1: print("Dolares: ", round((monto/3.75),2))
        case 2: print("Euros: ", monto/4.05)
        case _: print("Opción incorrecta!")
from decimal import ROUND_FLOOR
import math
def ejer4():
    print("Bienvenidos al programa de desarrollo de áreas\n")

    print("1. Cuadrado")
    print("2. Rectangulo")
    print("3. Triangulo")
    print("4. Circulo\n")


    opcion = int(input("Ingrese una opción: "))

    match opcion:
        case 1:
            lado = int(input("ingrese lado: "))
            print("Área de cuadrado: ", lado*lado)
        case 2:
            bse = int(input("Ingrese la base"))
            alt = int(input("Ingrese la altura"))
            print("Área del rectangulo:", bse*alt)
        case 3:
            bs = int(input("Ingrese la base"))
            at = int(input("Ingrese la altura"))
            print("Área del triangulo:", (bs*at)/2)
        case 4:
            radio = float("Ingrese la radio: ")
            print("Área del círculo: ", round((math.pi * radio**2),2))

        case _: print("Opción incorrecta!")

ejer4()       