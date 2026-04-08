# Actividad 1

nombre = input("Nombre: ")

while not nombre.isalpha():
    print("Error, solo letras")
    nombre = input("Nombre: ")

cantidad = input("Cantidad de productos: ")

while not cantidad.isdigit() or int(cantidad) <= 0:
    print("Error")
    cantidad = input("Cantidad de productos: ")

cantidad = int(cantidad)

total_sin = 0
total_con = 0

for i in range(cantidad):
    print(f"\nProducto {i+1}")
    
    precio = input("Precio: ")
    while not precio.isdigit():
        print("Error")
        precio = input("Precio: ")

    precio = int(precio)
    
    desc = input("Descuento (S/N): ").lower()
    while desc != "s" and desc != "n":
        print("Error")
        desc = input("Descuento (S/N): ").lower()
    
    total_sin += precio

    if desc == "s":
        total_con += precio * 0.9
    else:
        total_con += precio

ahorro = total_sin - total_con
promedio = total_con / cantidad

print("\n--- RESULTADOS ---")
print(f"Total sin descuentos: ${total_sin}")
print(f"Total con descuentos: ${total_con:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")




# Actividad 2

usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False


while intentos < 3:
    print(f"\nIntento {intentos+1}/3")
    
    usuario = input("Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido")
        acceso = True
        break
    else:
        print("Error: credenciales inválidas")
        intentos += 1


if not acceso:
    print("Cuenta bloqueada")


while acceso:
    print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
    
    opcion = input("Opción: ")

    
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 4:
        print("Error: opción inválida")
        opcion = input("Opción: ")

    opcion = int(opcion)

    
    if opcion == 1:
        print("Estado: Inscripto")

    elif opcion == 2:
        nueva = input("Nueva clave: ")
        
        if len(nueva) < 6:
            print("Error: mínimo 6 caracteres")
        else:
            confirmar = input("Confirmar clave: ")
            
            if nueva == confirmar:
                clave_correcta = nueva
                print("Clave cambiada correctamente")
            else:
                print("Error: no coinciden")

    elif opcion == 3:
        print("Seguí así, vas muy bien 💪")

    elif opcion == 4:
        print("Saliendo del sistema...")
        break

# Actividad 3

operador = input("Nombre operador: ")
while not operador.isalpha():
    print("Error")
    operador = input("Nombre operador: ")


lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while True:
    print("\n1) Reservar  2) Cancelar  3) Ver día  4) Resumen  5) Salir")
    opcion = input("Opción: ")

    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        print("Error")
        opcion = input("Opción: ")

    opcion = int(opcion)

    
    if opcion == 1:
        dia = input("Día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or int(dia) not in [1,2]:
            print("Error")
            dia = input("Día (1=Lunes, 2=Martes): ")

        dia = int(dia)

        nombre = input("Nombre paciente: ")
        while not nombre.isalpha():
            print("Error")
            nombre = input("Nombre paciente: ")

        if dia == 1:
            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Paciente repetido")
            elif lunes1 == "":
                lunes1 = nombre
            elif lunes2 == "":
                lunes2 = nombre
            elif lunes3 == "":
                lunes3 = nombre
            elif lunes4 == "":
                lunes4 = nombre
            else:
                print("No hay turnos")

        else:
            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Paciente repetido")
            elif martes1 == "":
                martes1 = nombre
            elif martes2 == "":
                martes2 = nombre
            elif martes3 == "":
                martes3 = nombre
            else:
                print("No hay turnos")

    
    elif opcion == 2:
        dia = input("Día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or int(dia) not in [1,2]:
            print("Error")
            dia = input("Día: ")

        dia = int(dia)

        nombre = input("Nombre paciente: ")
        while not nombre.isalpha():
            print("Error")
            nombre = input("Nombre paciente: ")

        if dia == 1:
            if lunes1 == nombre:
                lunes1 = ""
            elif lunes2 == nombre:
                lunes2 = ""
            elif lunes3 == nombre:
                lunes3 = ""
            elif lunes4 == nombre:
                lunes4 = ""
            else:
                print("No encontrado")

        else:
            if martes1 == nombre:
                martes1 = ""
            elif martes2 == nombre:
                martes2 = ""
            elif martes3 == nombre:
                martes3 = ""
            else:
                print("No encontrado")

    
    elif opcion == 3:
        dia = input("Día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or int(dia) not in [1,2]:
            print("Error")
            dia = input("Día: ")

        dia = int(dia)

        if dia == 1:
            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")
        else:
            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    
    elif opcion == 4:
        ocupados_lunes = (lunes1 != "") + (lunes2 != "") + (lunes3 != "") + (lunes4 != "")
        ocupados_martes = (martes1 != "") + (martes2 != "") + (martes3 != "")

        print("Lunes ocupados:", ocupados_lunes, "libres:", 4 - ocupados_lunes)
        print("Martes ocupados:", ocupados_martes, "libres:", 3 - ocupados_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate")

    
    elif opcion == 5:
        print("Sistema cerrado")
        break

# Actividad 4

energia = 100
tiempo = 12
cerraduras = 0
alarma = False
codigo = ""
racha_forzar = 0


nombre = input("Nombre: ")
while not nombre.isalpha():
    print("Error")
    nombre = input("Nombre: ")


while energia > 0 and tiempo > 0 and cerraduras < 3:
    
    print("\nEnergia:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras)

    print("1. Forzar")
    print("2. Hackear")
    print("3. Descansar")

    opcion = input("Opcion: ")

    while not opcion.isdigit() or int(opcion) not in [1,2,3]:
        print("Error")
        opcion = input("Opcion: ")

    opcion = int(opcion)

    
    if opcion == 1:
        print("Elegiste forzar")

        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        if racha_forzar == 3:
            alarma = True
            print("Alarma activada por abuso")

        else:
            if energia < 40:
                print("Riesgo de alarma")
                
                num = input("Elegí número 1-3: ")
                while not num.isdigit() or int(num) not in [1,2,3]:
                    print("Error")
                    num = input("Elegí número: ")

                if int(num) == 3:
                    alarma = True
                    print("Alarma activada!")
                else:
                    cerraduras += 1
                    print("Cerradura abierta!")

            else:
                cerraduras += 1
                print("Cerradura abierta!")

    
    elif opcion == 2:
        print("Hackeando...")

        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        for i in range(4):
            print("Progreso...")
            codigo += "A"

        if len(codigo) >= 8 and cerraduras < 3:
            cerraduras += 1
            print("Cerradura abierta automáticamente")

    
    elif opcion == 3:
        print("Descansando...")

        energia += 15
        if energia > 100:
            energia = 100

        tiempo -= 1
        racha_forzar = 0

        if alarma:
            energia -= 10
            print("Alarma activa: pierdes energía extra")

    
    if alarma and tiempo <= 3 and cerraduras < 3:
        print("Sistema bloqueado por alarma")
        break

if cerraduras == 3:
    print("GANASTE, abriste la bóveda")
elif energia <= 0 or tiempo <= 0:
    print("PERDISTE")
else:
    print("FIN DEL JUEGO")

# Actividad 5

vida_jugador = 100
vida_enemigo = 100
turno = 1

nombre = input("Nombre del jugador: ")
while not nombre.isalpha():
    print("Error")
    nombre = input("Nombre del jugador: ")


while vida_jugador > 0 and vida_enemigo > 0:
    
    print(f"\n--- Turno {turno} ---")
    print("Tu vida:", vida_jugador)
    print("Vida enemigo:", vida_enemigo)

    print("1. Atacar")
    print("2. Defender")
    print("3. Curarse")

    opcion = input("Opcion: ")

    while not opcion.isdigit() or int(opcion) not in [1,2,3]:
        print("Error")
        opcion = input("Opcion: ")

    opcion = int(opcion)

    
    if opcion == 1:
        print("Atacaste!")
        vida_enemigo -= 20

    elif opcion == 2:
        print("Te defendiste!")
        vida_jugador += 5

    elif opcion == 3:
        print("Te curaste!")
        vida_jugador += 15
        if vida_jugador > 100:
            vida_jugador = 100


    if vida_enemigo > 0:
        print("El enemigo ataca!")
        vida_jugador -= 15

    turno += 1

print("\n--- RESULTADO ---")
if vida_jugador > 0:
    print("GANASTE!")
else:
    print("PERDISTE!")