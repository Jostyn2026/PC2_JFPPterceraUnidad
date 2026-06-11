# Fundamentos de POO en Python JFPP:]
# Ejercicio4

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Se crea una clase llamada Perro. JFPP:]
# La clase es una plantilla para crear objetos. JFPP:]
class Perro:

    # Se crea un método llamado ladrar. JFPP:]
    # Un método es una función que está dentro de una clase. JFPP:]
    # self representa al objeto que ejecutará el método. JFPP:]
    def ladrar(self):

        # Esta instrucción muestra un mensaje en pantalla. JFPP:]
        # En este caso, representa el sonido que hace el perro. JFPP:]
        print("Guau")