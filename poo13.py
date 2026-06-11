# Fundamentos de POO en Python JFPP:]
# Ejercicio13

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Se crea una clase llamada Perro. JFPP:]
class Perro:

    # Método sonido. JFPP:]
    # Devuelve el sonido característico del perro. JFPP:]
    def sonido(self):

        # Retorna la palabra Guau. JFPP:]
        return "Guau"

# Se crea una clase llamada Gato. JFPP:]
class Gato:

    # Método sonido. JFPP:]
    # Tiene el mismo nombre que el método de la clase Perro. JFPP:]
    def sonido(self):

        # Retorna la palabra Miau. JFPP:]
        return "Miau"

# Se crea una lista llamada animales. JFPP:]
# Dentro de la lista se almacenan objetos de diferentes clases. JFPP:]
animales = [Perro(), Gato()]

# Se recorre cada objeto almacenado en la lista. JFPP:]
for animal in animales:

    # Se ejecuta el método sonido() de cada objeto. JFPP:]
    # Dependiendo del objeto, el resultado será diferente. JFPP:]
    print(animal.sonido())