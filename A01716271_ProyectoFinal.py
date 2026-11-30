import random
import biblioteca #Importación de biblioteca personal
import matplotlib.pyplot as plt

#Listas y diccionarios globales

#Se utiliza una lista de listas, como en el memorama, para representar los estacionamientos, cada lista representa un estacionamiento.
estacionamientos = [[], [], [], [], [], [], [], []]

#Se utiliza la placa como identificador del vehiculo, así se almacena con facilidad.
vehiculos = {}

#Hacemos un diccionario global para almacenar las estadísticas de cuantas personas de cada tipo hay en el campus estacionados
estadisticas = {
    "alumno": 0,
    "profesor": 0,
    "asignado": 0,
    "visitante": 0,
    }


# Creamos los estacionamientos disponibles
def crear_estacionamientos():
    numero = 1
    for i in range(8):
        for j in range(100):
            estacionamientos[i].append(numero)
            numero += 1

# Función que determina la persona correspondiente
def tipopersona(persona1):
    
    match persona1:
        case "alumno":
            return tipoalumno()
        case "profesor":
            return tipoprofesor()
        case "asignado":
            return tipoasignado()
        case "visitante":
            return tipovisitante()


#Función que determina el estacionamiento correspondiente dependiendo de a donde te dirijes
#Aquí se escribe el cartel de si eres alumno y su función correspondiente
def tipoalumno():
    
    print("Si te diriges al Edificio 1 o al 2, escribe a continuación: Primer estacionamiento")
    print("Si te diriges a la zona cercana al edifio 3 o 4 o 5 escribe a continuación: Segundo estacionamiento")
    print("Si te diriges al auditorio, plaza roja o centro de congresos escribe a continuación: Tercer Estacionamiento")
    print("Si te diriges al complejo borregos 2 o al centro estudiantil escribe a continuación: Cuarto estacionamiento")
    print("Si te diriges al edificio 13, 14 o alrededores, escribe a continuación: Quinto estacionamiento")
    print("Si te diriges a PrepaTec escribe a continuación: Sexto estacionamiento")
    print("Si te diriges a parque tecnológico esta no es tu entrada.")
    print("Si no tienes un destino especifico, te asignaremos un espacio aleatorio en el tercer estacionamiento.")
    
    lugar = input("Selecciona una opción").lower()
    
    #Se determina el estacionamiento
    #Aquí el ciclo while evita errores con cualquier otro tipo de texto
    
    while lugar != "primer estacionamiento" and lugar != "segundo estacionamiento" and lugar != "tercer estacionamiento" and lugar != "cuarto estacionamiento" and lugar != "quinto estacionamiento" and lugar != "sexto estacionamiento" and lugar != "sin destino":
        print("Escribe una opción válida.")
        lugar = input("Inténtalo de nuevo: ").lower()
    if lugar == "primer estacionamiento":
        return 0
    elif lugar == "segundo estacionamiento":
        return 1
    elif lugar == "tercer estacionamiento":
        return 2
    elif lugar == "cuarto estacionamiento":
        return 3
    elif lugar == "quinto estacionamiento":
        return 4
    elif lugar == "sexto estacionamiento":
        return 5
    elif lugar == "sin destino":
        return 2
    
# Aquí se escribe el cartel de si eres profesor y su función correspondiente
def tipoprofesor():
    print("El estacionamiento al que se deberá dirigir es el del Welcome Center.")
    return None

#La función tipo asignado tendría dirigir a la persona a un espacio previamente adquirido, pero como no tengo aceso a bases datos o algo parecido, entonces lo mantengo
#con la misma estructura de profesor, pero la función debería recibir la placa correspondiente que ya deberia estar asignada y aumentar el contador de las estadísticas
#ademas de que ese espacio no debería estar disponible en la función de mostrar disponible
def tipoasignado():
    print("Diríjase hacia su lugar establecido.")
    return None


# Aquí se escribe el cartel de si eres visitante
# y se te asigna estacionamiento exclusivamente en el 3
def tipovisitante():
    
    print("Al ser visitante, se te asigno un estacionamiento en el 3")
    return 2


#asignamos un espacio del estacionamiento y eliminamos en la lista global
def asignar_espacio(estacionamiento):
    if len(estacionamientos[estacionamiento]) == 0:
        print("No hay espacios disponibles en este estacionamiento")
        return None
    else:
        posicion = random.randint(0, len(estacionamientos[estacionamiento]) - 1)
        espacio = estacionamientos[estacionamiento].pop(posicion)
        return espacio


#Funcion de registro que anteriormente no podía hacer
def registro():
    #ponemos la placa en mayúsculas para que no se pueda registrar otra igual
    print("Ingresa la placa de tu vehículo")
    placa = input().upper()
    
    if placa in vehiculos:
        print("Este vehículo ya está registrado")
        return True
    
    else:
        persona = input("¿Eres alumno, profesor, asignado o visitante?").lower()
        
        #Validamos el tipo de persona 
        while persona != "alumno" and persona != "profesor" and persona != "asignado" and persona != "visitante":
            print("Escribe una opción válida.")
            persona = input("Inténtalo de nuevo: ").lower()
            
        estacionamiento = tipopersona(persona)
        
        #Como profesor no queda en el estacionamiento general, aun asi lo tenemos que guardar en estadísticas
        if persona == "profesor":
            estacionamiento = 7
        
        #Pasa algo parecido con los asignados, pero como aun no esta distinguido que espacio es lo deamos igual que profesor
        if persona == "asignado":
            estacionamiento = 6
            
        if estacionamiento != None:
            espacio = asignar_espacio(estacionamiento)
            
            if espacio != None:
                #almacena datos del vehículo
                vehiculos[placa] = [persona, estacionamiento, espacio]
                estadisticas[persona] += 1
                biblioteca.guardar_registros(vehiculos)
                print("Vehículo registrado")
                print("Tu espacio asignado es:", espacio)
                return True
            
        return False

# Hacemos una función para que al salir el espacio quede libre
def retirar_vehiculo():
    placa = input("Ingresa la placa de tu vehículo").upper()
    
    #Se busca la placa en el diccionario de vehículos y lo elimina, también de las estadísticas
    if placa in vehiculos:
        persona = vehiculos[placa][0]
        estacionamiento = vehiculos[placa][1]
        espacio = vehiculos[placa][2]
        
        #Actualizamos la estadísticas
        estadisticas[persona] -= 1
        
        #Eliminamos el vehiculo
        vehiculos.pop(placa)
        
        #liberamos el espacio
        if estacionamiento != None and espacio != None: #Aseguramiento de que no esté lleno
            estacionamientos[estacionamiento].append(espacio)
            print("El espacio", espacio, "está disponible nuevamente.")
            
        #Actualizamos los registros
        biblioteca.guardar_registros(vehiculos)
        print("Vehiculo retirado correctamente.")
        
    else:
        print("No se encontró ningún vehículo con dicha placa")


# Se muestran los espacios disponibles de cada estacionamiento
def mostrar_disponibles():
    for i, espacios in enumerate(estacionamientos):
        disponibles = len(espacios)
        
        if i == 6:
            print("Estacionamiento 7 (Asignados):", disponibles, "espacios disponibles")
        elif i == 7:
            print("Esatcionamiento 8 (Welcome Center):", disponibles, "espacios disponibles")
        else:
            print("Estacionamiento", i+1,":", disponibles, "espacios disponibles")

#Funcion nueva, muestra el estacionamiento en forma de matriz
def mostrar_matriz():
    numero = input("¿Qué estacionamiento deseas consultar? (1-8): ")
    
    while not numero.isdigit():
        print("Escribe un número válido")
        numero = input("Inténtalo de nuevo: ")
        
    numero = int(numero)
    
    if numero >= 1 and numero <= 8:
        indice = numero -1
        matriz = []
        
        for fila in range(10):
            fila_actual = []
            
            for columna in range(10):
                espacio = indice *100 + fila *10 + columna + 1
                
                if espacio in estacionamientos[indice]:
                    fila_actual.append(espacio)
                else:
                    fila_actual.append("X")
                    
            matriz.append(fila_actual)
            
        print("Estacionamiento:", numero)
        
        for fila in matriz:
            print(fila)
    else:
        print("Estacionamiento no válido.")
        
#Función que muestra una gráfica de los vehiculos por estacionamiento
def mostrar_grafica():
    nombres = []
    ocupado = []
    
    for i in range(8):
        nombres.append("Estacionamiento " + str(i + 1))
        ocupado.append(100 - len(estacionamientos[i]))
        
    plt.bar(nombres, ocupado)
    plt.title("Vehiculos por estacionamiento")
    plt.xlabel("Estacionamientos")
    plt.ylabel("Vehiculos estacionados")
    plt.ylim(0, 100)
    plt.show()
#Función que muestra cuántos vehículos registrados permanecen dentro del campus
def mostrar_estadisticas():
    print("Estadísticas del campus:")
    for persona in estadisticas:
        print(persona,":", estadisticas[persona])


#Display del menú y opción
def menu():

    print("""
     Opciones disponibles:
     1. Retirar vehículo
     2. Consultar espacios disponibles
     3. Consultar estadísticas
     4. Salir
     5. Registrar otro vehículo (para pruebas)
     6. Mostrar matriz de estacionamiento
     7. Mostrar grafica de estacionamientos""")
    
    opcion = input("Seleccione una opción")
    
    return opcion


#Funcion principal donde se despliega el menú interaccionable
def main():
    crear_estacionamientos()
    biblioteca.cargar_registros(vehiculos, estacionamientos, estadisticas)
    
    print("Bienvenido a Tec de Monterrey Campus QRO")
    print("Registrate para poder avanzar.")
    op = input("s/n").lower()
    
    if op == "s":
        registrado = registro()

        if registrado == False:
            print("No puede avanzar sin estar registrado.")
    else:
        registrado = False
            
    while registrado:
        opcion = menu()
        
        match opcion:
            case "1":
                retirar_vehiculo()
            case "2":
                mostrar_disponibles()
            case "3":
                mostrar_estadisticas()
            case "4":
                registrado = False
            case "5":
                registro()
            case "6":
                mostrar_matriz()
            case "7":
                mostrar_grafica()
            case _:
                print("Selecicona una opción válida")


main()

