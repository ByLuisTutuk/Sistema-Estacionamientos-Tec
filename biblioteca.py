#Funcion para cargar los registros guardados
def cargar_registros(vehiculos, estacionamientos, estadisticas):
    archivo = open("registros.txt", "r")

    for linea in archivo:
        datos = linea.strip().split(",")
        placa = datos[0]
        persona = datos[1]

        if datos[2] == "None":

            if persona == "profesor":
                estacionamiento = 7

            elif persona == "asignado":
                estacionamiento = 6

            else:
                estacionamiento = None

            if estacionamiento != None:
                if len(estacionamientos[estacionamiento]) > 0: #Revisa si no estan llenos los estacionamientos
                    espacio = estacionamientos[estacionamiento].pop(0)
                else:
                    espacio = None
            else:
                espacio = None

        else:
            estacionamiento = int(datos[2])
            espacio = int(datos[3])

        vehiculos[placa] = [persona, estacionamiento, espacio]
        estadisticas[persona] += 1

        if estacionamiento != None and datos[2] != "None":
            estacionamientos[estacionamiento].remove(espacio)

    archivo.close()
    
    guardar_registros(vehiculos)
    
#Funcion para guardar los registros actuales
def guardar_registros(vehiculos):
    archivo = open("registros.txt", "w")
    
    for placa in vehiculos:
        persona = vehiculos[placa][0]
        estacionamiento = vehiculos[placa][1]
        espacio = vehiculos[placa][2]
        
        archivo.write(placa + "," + persona + "," +
                      str(estacionamiento) + "," +
                      str(espacio) + "\n")
        
    archivo.close()