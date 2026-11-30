Sistema de administración de estacionamientos – Tec de Monterrey

Descripción del proyecto

Este proyecto forma parte del proyecto integrador de la materia TC1038, del Tecnológico de Monterrey.

El programa tiene como objetivo facilitar la asignación de espacios de estacionamiento dentro del campus, buscando optimizar el uso de los espacios disponibles y reducir el tiempo que los usuarios dedican a buscar un lugar.

La asignación se realiza dependiendo del tipo de persona que ingresa al campus y, en el caso de los alumnos, de la zona a la que se dirigen.

Funcionamiento del programa

Al iniciar, el programa solicita al usuario confirmar si desea registrarse. Posteriormente, solicita la placa del vehículo y el tipo de persona que ingresa.

Las placas pueden ingresarse sin caracteres especiales. Por ejemplo, en lugar de escribir VKL-014-C, se debe ingresar VKL014C.

Existen cuatro tipos de usuarios:

Alumno: recibe un estacionamiento dependiendo de la zona del campus a la que se dirige. Puede elegir entre seis estacionamientos diferentes.

Profesor: recibe un espacio en el estacionamiento 8, correspondiente al Welcome Center.

Asignado: recibe un espacio en el estacionamiento 7, destinado a personas que cuentan con un lugar previamente asignado.

Visitante: recibe un espacio en el estacionamiento 3. Este estacionamiento también puede ser utilizado por alumnos.

Una vez realizado el registro, la biblioteca propia del programa guarda automáticamente los datos del vehículo en un archivo de texto. Se almacena la siguiente información:

Placa del vehículo.

Tipo de persona.

Estacionamiento asignado.

Número de espacio.

Después del registro, el usuario puede acceder al menú principal, que cuenta con siete opciones:

Opciones del menú

1. Retirar vehículo

Permite retirar un vehículo cuando sale del campus. El espacio correspondiente vuelve a estar disponible y se actualiza el archivo de registros.

2. Consultar espacios disponibles

Muestra la cantidad de espacios disponibles en cada uno de los ocho estacionamientos.

3. Consultar estadísticas

Muestra cuántos vehículos de cada tipo de usuario permanecen actualmente dentro del campus.

4. Salir

Permite salir del menú principal.

5. Registrar otro vehículo

Permite registrar un vehículo adicional sin reiniciar el programa. Esta opción se conservó principalmente para facilitar las pruebas del sistema.

6. Mostrar matriz de estacionamiento

Permite consultar la distribución de espacios de un estacionamiento específico mediante una matriz de dos dimensiones de 10 × 10.

Los números representan espacios disponibles, mientras que la letra X representa espacios ocupados.

7. Mostrar gráfica de estacionamientos

Genera una gráfica que muestra la cantidad de vehículos estacionados en cada uno de los ocho estacionamientos. A diferencia de las estadísticas, esta opción permite visualizar la distribución de vehículos por estacionamiento.

Consideraciones y limitaciones

El programa está diseñado como una simulación de un sistema de acceso al estacionamiento del campus.

En una implementación real, el registro se realizaría automáticamente mediante la lectura de placas o la identificación del estudiante, sin necesidad de mostrar un menú al ingresar.

Asimismo, el almacenamiento de información se realizaría mediante una base de datos, en lugar de utilizar archivos de texto. Sin embargo, debido al alcance del proyecto y a los temas abordados durante el curso, se implementó una solución simplificada mediante archivos .txt.

También se estableció que cada estacionamiento contara con 100 espacios, dando como resultado ocho estacionamientos y 800 espacios representados en el programa. Esta cantidad es únicamente una decisión de diseño para mantener una estructura uniforme y facilitar la implementación de las matrices.

En una aplicación real, la cantidad de espacios tendría que corresponder a la distribución física del campus, por lo que sería necesario adaptar las dimensiones y la organización de las matrices.

Por lo tanto, este proyecto representa una versión simplificada de un sistema que podría ampliarse para administrar los estacionamientos de todo el campus.

Archivos del proyecto

A01716271_ProyectoFinal.py: programa principal. Contiene las funciones de registro, asignación, retiro, consultas, estadísticas y visualización.

biblioteca.py: biblioteca propia que contiene las funciones para cargar y guardar los registros de los vehículos.

registros.txt: archivo de texto donde se almacena la información de los vehículos registrados.

Requisitos e instalación

El programa está desarrollado en Python y utiliza la biblioteca externa Matplotlib para generar las gráficas.

Para instalar Matplotlib, ejecutar el siguiente comando:

pip install matplotlib

También es necesario mantener los archivos A01716271_ProyectoFinal.py, biblioteca.py y registros.txt dentro de la misma carpeta.

Para ejecutar el programa:

python A01716271_ProyectoFinal.py

Tomar en cuenta que los archivos "A01716271_AP2" y "A01716271_AP3" son avances premilinares del proyecto y no la versión final.

Autor

Luis David Andrade Jiménez

Estudiante de primer semestre de Ingeniería en Tecnologías Computacionales.

Tecnológico de Monterrey.
