from decimal import Decimal, getcontext 

getcontext().prec = 10

def menu():
    print("Bienvenido al banco x. \n"  + 
    "Elige la acción que deseas realizar:\n" +
    "1. Ingresar dinero\n" +
    "2. Retirar dinero\n" +
    "3. Mostrar saldo\n" + 
    "0. Salir")

 



menu ()
saldo = Decimal('0')
respuestaMenu = input()
while respuestaMenu != '0':
    if(respuestaMenu == '1'):
        cantidad_ingreso = Decimal(int(input("Introduzca la cantidad de dinero que desea ingresar \n")))
        saldo = cantidad_ingreso + saldo
        print(f"Muy bien. Has ingresado {cantidad_ingreso} euros")
    elif(respuestaMenu == '2'):
        cantidad_sacar = Decimal(int(input("Introduzca qué cantidad deseas sacar \n")))
        if(saldo <= cantidad_sacar):
            print("No hay cantidad suficiente")
        else:
            cantidad_sacar -= saldo
            print(f"Has retirado {cantidad_sacar} euros")
    elif(respuestaMenu == '3'):
        print(f"Tienes un saldo de {saldo} euros.")
    menu()
    respuestaMenu=input()


