# Fundamentos de POO en Python JFPP:]
# Ejercicio5

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Se crea una clase. JFPP:]
# NombreClase debe reemplazarse por el nombre que deseamos dar a la clase. JFPP:]
class NombreClase:

    # Se define el método constructor. JFPP:]
    # __init__ se ejecuta automáticamente al crear un objeto. JFPP:]
    # self representa al objeto actual. JFPP:]
    # atributo1 y atributo2 son parámetros que recibirá el constructor. JFPP:]
    def __init__(self, atributo1, atributo2):

        # Se crea el atributo atributo1 dentro del objeto. JFPP:]
        # Se almacena el valor recibido en el parámetro atributo1. JFPP:]
        self.atributo1 = atributo1

        # Se crea el atributo atributo2 dentro del objeto. JFPP:]
        # Se almacena el valor recibido en el parámetro atributo2. JFPP:]
        self.atributo2 = atributo2