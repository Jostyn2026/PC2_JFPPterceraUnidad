# Fundamentos de POO en Python JFPP:]
# Ejercicio12

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Se crea una clase llamada Animal. JFPP:]
# Esta será la clase padre o superclase. JFPP:]
class Animal:

    # Se define un método llamado sonido. JFPP:]
    # Este método devuelve un sonido genérico. JFPP:]
    def sonido(self):

        # Retorna el texto "Sonido genérico". JFPP:]
        return "Sonido genérico"

# Se crea una clase llamada Perro. JFPP:]
# Entre paréntesis se indica que Perro hereda de Animal. JFPP:]
# Perro se convierte en la clase hija o subclase. JFPP:]
class Perro(Animal):

    # Se crea nuevamente el método sonido. JFPP:]
    # Este método reemplaza al método sonido heredado de Animal. JFPP:]
    def sonido(self):

        # Retorna el sonido específico del perro. JFPP:]
        return "Guau"

# Se crea un objeto llamado mi_perro JFPP:]
# utilizando la clase Perro. JFPP:]
mi_perro = Perro()

# Se ejecuta el método sonido() del objeto. JFPP:]
# Como Perro tiene su propio método sonido(), JFPP:]
# se ejecuta el de la clase Perro y no el de Animal. JFPP:]
print(mi_perro.sonido())