# Fundamentos de POO en Python JFPP:]
# Ejercicio7

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Se crea una clase llamada Carro. JFPP:]
# La clase sirve como plantilla para crear objetos. JFPP:]
class Carro:

    # Se define el constructor de la clase. JFPP:]
    # Este método se ejecuta automáticamente cuando se crea un objeto. JFPP:]
    # self representa al objeto actual. JFPP:]
    # color es un dato que recibirá el objeto. JFPP:]
    def __init__(self, color):

        # Se crea un atributo de instancia llamado color. JFPP:]
        # El atributo pertenece únicamente al objeto que se está creando. JFPP:]
        # Se almacena el valor recibido en el parámetro color. JFPP:]
        self.color = color