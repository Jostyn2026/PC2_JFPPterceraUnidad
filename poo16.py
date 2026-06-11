# Fundamentos de POO en Python JFPP:]
# Ejercicio16

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Se crea una clase llamada CuentaBancaria. JFPP:]
# Esta clase servirá como plantilla para crear cuentas bancarias. JFPP:]
class CuentaBancaria:

    # Constructor de la clase. JFPP:]
    # titular recibe el nombre del propietario de la cuenta. JFPP:]
    # saldo=0 indica que si no se envía un saldo, JFPP:]
    # automáticamente iniciará con cero. JFPP:]
    def __init__(self, titular, saldo=0):

        # Atributo público que almacena el nombre del titular. JFPP:]
        self.titular = titular

        # Atributo privado que almacena el saldo. JFPP:]
        # Los dos guiones bajos indican encapsulamiento. JFPP:]
        self.__saldo = saldo

    # Método para depositar dinero. JFPP:]
    def depositar(self, cantidad):

        # Suma la cantidad recibida al saldo actual. JFPP:]
        self.__saldo += cantidad

        # Muestra un mensaje confirmando el depósito. JFPP:]
        print(f"Depósito de {cantidad} realizado.")

    # Método para retirar dinero. JFPP:]
    def retirar(self, cantidad):

        # Verifica si existe saldo suficiente. JFPP:]
        if cantidad <= self.__saldo:

            # Resta la cantidad al saldo disponible. JFPP:]
            self.__saldo -= cantidad

            # Muestra mensaje de retiro exitoso. JFPP:]
            print(f"Retiro de {cantidad} realizado.")

        else:

            # Muestra mensaje si el saldo es insuficiente. JFPP:]
            print("Saldo insuficiente.")

    # Método para mostrar el saldo actual. JFPP:]
    def mostrar_saldo(self):

        # Muestra el saldo disponible. JFPP:]
        print(f"Saldo disponible: {self.__saldo}")


# Se crea un objeto llamado cuenta. JFPP:]
# Titular = Carlos JFPP:]
# Saldo inicial = 100 JFPP:]
cuenta = CuentaBancaria("Carlos", 100)

# Se deposita 50 al saldo. JFPP:]
cuenta.depositar(50)

# Se retiran 30 del saldo. JFPP:]
cuenta.retirar(30)

# Se muestra el saldo final. JFPP:]
cuenta.mostrar_saldo()