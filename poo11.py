# Fundamentos de POO en Python JFPP:]
# Ejercicio11

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)

# Se crea una clase llamada CuentaBancaria. JFPP:]
# Esta clase servirá como plantilla para crear objetos JFPP:]
# que representen cuentas bancarias. JFPP:]
class CuentaBancaria:

    # Constructor de la clase. JFPP:]
    # Se ejecuta automáticamente cuando se crea un objeto. JFPP:]
    # saldo es un dato que recibirá el objeto. JFPP:]
    def __init__(self, saldo):

        # Se crea un atributo privado llamado __saldo. JFPP:]
        # Los dos guiones bajos indican encapsulamiento. JFPP:]
        # El saldo queda protegido dentro del objeto. JFPP:]
        self.__saldo = saldo

    # Se crea un método llamado mostrar_saldo. JFPP:]
    # Este método permitirá visualizar el saldo almacenado. JFPP:]
    def mostrar_saldo(self):

        # Muestra el valor del atributo privado __saldo. JFPP:]
        print(self.__saldo)