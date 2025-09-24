from pprint import PrettyPrinter
from string import printable


def examen_T1():
    input(facultad,carrera,creditos, notas, forma_de_pago)
    float(costo,_desc_colegio,desc_ciclo,desc_credito)
    costo = 0
    facultad = medicina,ingenieria,negocios,educacion
    carrera = medicina, enfermeria,psicologia,nutricion
    opcion = input("Ingrese la facultad que estudia: ([1]medicina , [2] ingieneria, [3]negocios, [4]educacion))")
    if facultad == medicina:

        print(input("ingrese la carrera: "))
        print(input("medicina - enfermeria - psicologia - nutricion "))

        if carrera == medicina:
           costo = 22.500
           medicina = costo
           print(input(f" el costo de la carrera de enfermeria es: {medicina}"))
        
        elif carrera == enfermeria:
            costo = 15.300
            enfermeria = costo
            print(input(f" el costo de la carrera de enfermeria es: {enfermeria}"))
        elif carrera == psicologia:
            costo = 12.000
            psicologia = costo 
            print(input(f" el costo de la carrera de enfermeria es: {psicologia}"))
        elif carrera == nutricion:
            costo = 10.000
            nutricion = costo
            print(input(f" el costo de la carrera de enfermeria es: {nutricion}"))
        else:
            print(input("Por favor ingresar la carrera"))


    elif facultad == ingenieria:

        print(input("ingrese la carrera: "))
        print(input("eletronica - sistemas - industrial - mecatronica "))

        if carrera == electronica:
           costo = 17.000
           electronica = costo
           print(input(f" el costo de la carrera de enfermeria es: {medicina}"))
        
        elif carrera == sistemas:
            costo = 17.500
            sistemas = costo
            print(input(f" el costo de la carrera de enfermeria es: {enfermeria}"))
        elif carrera == industrial:
            costo = 17.500
            industrial = costo 
            print(input(f" el costo de la carrera de enfermeria es: {psicologia}"))
        elif carrera == mecatronica:
            costo = 20.300
            mecatronica = costo
            print(input(f" el costo de la carrera de enfermeria es: {nutricion}"))
        else:
            print(input("Por favor ingresar la carrera"))

    elif facultad == negocios:
        print(input("ingrese la carrera: "))
        print(input("administracion - contabilidad - marketing"))

        if carrera == administracion:
           costo = 22.500
           administracion = costo
           print(input(f" el costo de la carrera de enfermeria es: {medicina}"))
        
        elif carrera == contabilidad:
            costo = 15.300
            contabilidad = costo
            print(input(f" el costo de la carrera de enfermeria es: {enfermeria}"))
        elif carrera == marketing:
            costo = 12.000
            marketing = costo 
            print(input(f" el costo de la carrera de enfermeria es: {psicologia}"))
        else:
            print(input("Por favor ingresar la carrera"))


    
    elif carrera == educacion:
        print(input("ingrese la carrera: "))
        print(input("medicina - enfermeria - psicologia - nutricion "))

        if carrera == inicial:
           costo = 12.000
           inicial = costo
           print(input(f" el costo de la carrera de enfermeria es: {medicina}"))
        
        elif carrera == primaria:
            costo = 12.000
            primaria = costo
            print(input(f" el costo de la carrera de enfermeria es: {enfermeria}"))
        elif carrera == psicologia:
            costo = 12.000
            psicologia = costo 
            print(input(f" el costo de la carrera de enfermeria es: {psicologia}"))
        elif carrera == secundaria:
            costo = 12.000
            secundaria = costo
            print(input(f" el costo de la carrera de enfermeria es: {nutricion}"))
    else: 
        print(input("Por favor ingresar una facultad"))

    print(input("Ingresar los creditos de estudio"))
    creditos = 0
    if creditos >=1 and creditos <=12:
        desc_credito = costo*0.75
    elif creditos >=13 and creditos <=22:
        desc_credito = costo*1.00
    elif creditos >=23 and creditos <= 26:
            desc_credito = costo*1.15
    
    print(input("ingresar el promedio de notas generales: "))
    notas = int
    if notas >=16:
            desc_nota= costo*0.10
    else:
            print(input("Ingrese correctamente la nota: "))
    print(input("Ingrese el colegio donde provienre (nacional o privada)"))
    colegio = input(nacional, privada)
    desc_colegio = 0
    if colegio == nacional:
            desc_colegio = costo*0.15
    elif colegio == privada:
            print(input(" No genera descuento.. "))
    else:
            print(input("Ingresar el colegio: "))
    print(input("Ingresar el pago"))
        
      

   

examen_T1()




