# Fundamentos de POO en Python JFPP:]
# Ejercicio6

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Se crea una clase llamada Persona. JFPP:]
# La clase sirve como plantilla para crear objetos de tipo Persona. JFPP:]
class Persona:

    # Se define el método constructor. JFPP:]
    # Este método se ejecuta automáticamente al crear un objeto. JFPP:]
    # self representa al objeto actual. JFPP:]
    # nombre y edad son datos que recibirá el objeto. JFPP:]
    def __init__(self, nombre, edad):

        # Se crea el atributo nombre dentro del objeto. JFPP:]
        # Se almacena el valor recibido en el parámetro nombre. JFPP:]
        self.nombre = nombre

        # Se crea el atributo edad dentro del objeto. JFPP:]
        # Se almacena el valor recibido en el parámetro edad. JFPP:]
        self.edad = edad

# Se crea un objeto llamado persona1 utilizando la clase Persona. JFPP:]
# Se envían dos datos al constructor: JFPP:]
# nombre = "Carlos" JFPP:]
# edad = 30 JFPP:]
persona1 = Persona("Carlos", 30)

# Se imprime el valor almacenado en el atributo nombre JFPP:]
# del objeto persona1. JFPP:]
# El resultado que aparecerá en pantalla será: Carlos JFPP:]
print(persona1.nombre)