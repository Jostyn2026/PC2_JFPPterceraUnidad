# Fundamentos de POO en Python JFPP:]
# Ejercicio1

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Se crea una clase llamada Carro JFPP:]
class Carro:

    # Constructor de la clase JFPP:]
    # Se ejecuta automáticamente al crear un objeto JFPP:]
    def __init__(self, marca, modelo):

        # Se crea el atributo marca JFPP:]
        # y se guarda el valor recibido en el parámetro marca JFPP:]
        self.marca = marca

        # Se crea el atributo modelo JFPP:]
        # y se guarda el valor recibido en el parámetro modelo JFPP:]
        self.modelo = modelo

# Se crea un objeto llamado mi_carro JFPP:]
# La marca será Toyota y el modelo será Corolla JFPP:]
mi_carro = Carro("Toyota", "Corolla")

# Se imprime el atributo marca del objeto mi_carro JFPP:]
print(mi_carro.marca) # Resultado: Toyota JFPP:]