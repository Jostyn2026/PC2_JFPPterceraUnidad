# Fundamentos de POO en Python JFPP:]
# Ejercicio3

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Se crea una clase llamada Perro. JFPP:]
# La clase es una plantilla para crear objetos de tipo Perro. JFPP:]
class Perro:

    # Se define el constructor de la clase. JFPP:]
    # Este método se ejecuta automáticamente cuando se crea un objeto. JFPP:]
    # self representa al objeto actual. JFPP:]
    # nombre recibe el nombre del perro. JFPP:]
    # raza recibe la raza del perro. JFPP:]
    def __init__(self, nombre, raza):

        # Se crea el atributo nombre dentro del objeto. JFPP:]
        # self.nombre pertenece al objeto. JFPP:]
        # Se almacena el valor recibido en el parámetro nombre. JFPP:]
        self.nombre = nombre

        # Se crea el atributo raza dentro del objeto. JFPP:]
        # self.raza pertenece al objeto. JFPP:]
        # Se almacena el valor recibido en el parámetro raza. JFPP:]
        self.raza = raza