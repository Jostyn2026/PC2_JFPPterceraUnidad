# Fundamentos de POO en Python JFPP:]
# Ejercicio9

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Se crea una clase llamada Perro. JFPP:]
# La clase es una plantilla para crear objetos de tipo Perro. JFPP:]
class Perro:

    # Se define un método llamado ladra. JFPP:]
    # Un método es una función que pertenece a una clase. JFPP:]
    # self represents al objeto que ejecutará el método. JFPP:]
    def ladra(self):

        # Muestra en pantalla el sonido que hace el perro. JFPP:]
        print("Guau")

# Se crea un objeto llamado mi_perro JFPP:]
# a partir de la clase Perro. JFPP:]
mi_perro = Perro()

# El objeto mi_perro ejecuta el método ladra(). JFPP:]
# Al ejecutarse, se mostrará el mensaje "Guau". JFPP:]
mi_perro.ladra()
