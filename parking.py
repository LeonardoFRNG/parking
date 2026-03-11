cupos = 10
parqueadero = []

opcion = 1
print("Bienvenido al parqueadero cumbia")
while opcion < 4:
    print('1. Ingresar')
    print('2. Retirar')
    print('3. Ver parqueadero')
    print('4. Ingresar')
    opcion = int(input("escoga una opcion\n"))
    
    match opcion:
        
        case 1:
            if len(parqueadero) < 10:
                placa = input("Ingrese la placa\n").upper()
            if placa in parqueadero:
                print("este vehiculo ya esta ingresado")
            else:
                parqueadero.append(placa)
                print("Este vehiculo ya esta ingresado")
        case 2:
            if len(parqueadero) > 0:
                placa = input("Ingrese la placa\n").upper()
                if placa in parqueadero:
                    parqueadero.remove(placa)
                    print(f"Vehiculo retirado: {placa}")
                else:
                    print(f"el vehiculo {placa} no esta ingresado")
            else:
                print("Parqueadero vacio!")
        case 3:
            print(parqueadero)
            break
        case _:
            print("Adios")
            break