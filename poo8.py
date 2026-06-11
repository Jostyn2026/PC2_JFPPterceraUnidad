# Fundamentos de POO en Python JFPP:]
# Ejercicio8

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Se crea una clase llamada Carro. JFPP:]
# La clase servirá como plantilla para crear objetos. JFPP:]
class Carro:

    # Se crea un atributo de clase llamado ruedas. JFPP:]
    # Este atributo pertenece a la clase Carro. JFPP:]
    # Todos los objetos creados a partir de esta clase JFPP:]
    # compartirán este mismo valor. JFPP:]
    ruedas = 4

# Se muestra el valor del atributo de clase ruedas. JFPP:]
# No es necesario crear un objeto para acceder a él. JFPP:]
# Se accede directamente utilizando el nombre de la clase. JFPP:]
print(Carro.ruedas)