# Fundamentos de POO en Python JFPP:]
# Ejercicio14

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Se crea una clase llamada CuentaBancaria JFPP:]
class CuentaBancaria:

    # Constructor de la clase JFPP:]
    def __init__(self, saldo):

        # Atributo privado JFPP:]
        # El usuario no debe modificarlo directamente JFPP:]
        self.__saldo = saldo

    # Método público para depositar dinero JFPP:]
    def depositar(self, cantidad):

        # Proceso interno oculto al usuario JFPP:]
        self.__saldo += cantidad

        print("Depósito realizado correctamente")

    # Método público para consultar saldo JFPP:]
    def consultar_saldo(self):

        # Devuelve el saldo actual JFPP:]
        return self.__saldo

# Crear objeto JFPP:]
cuenta = CuentaBancaria(1000)

# Depositar dinero JFPP:]
cuenta.depositar(500)

# Consultar saldo JFPP:]
print("Saldo actual:", cuenta.consultar_saldo())
