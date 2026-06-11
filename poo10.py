# Fundamentos de POO en Python JFPP:]
# Ejercicio10

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Se crea una clase llamada Persona. JFPP:]
# La clase sirve como plantilla para crear objetos. JFPP:]
class Persona:

    # Se define un método llamado saludar. JFPP:]
    # self representa al objeto que ejecuta el método. JFPP:]
    # nombre es un parámetro que recibirá información cuando el método sea llamado. JFPP:]
    def saludar(self, nombre):

        # Se muestra un mensaje en pantalla. JFPP:]
        # La f antes de las comillas indica una f-string. JFPP:]
        # Permite insertar el valor de la variable nombre dentro del texto. JFPP:]
        print(f"Hola, {nombre}")

# Se crea un objeto llamado p a partir de la clase Persona. JFPP:]
p = Persona()

# El objeto p ejecuta el método saludar(). JFPP:]
# Se envía el valor "Ana" como argumento al parámetro nombre. JFPP:]
p.saludar("Ana")