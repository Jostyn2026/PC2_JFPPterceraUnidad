# Fundamentos de POO en Python JFPP:]
# Ejercicio15

import pyfiglet
from colorama import init, Fore, Style


titulo = pyfiglet.figlet_format("jostyn")
print(Fore.BLUE + titulo + Style.RESET_ALL)


# Clase Alumno JFPP:]
class Alumno:

    # Constructor JFPP:]
    def __init__(self, nombre, nota1, nota2):

        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2

    # Método para calcular promedio JFPP:]
    def mostrar_promedio(self):

        promedio = (self.nota1 + self.nota2) / 2

        return promedio

# Crear objeto JFPP:]
alumno1 = Alumno("Carlos", 80, 90)

# Mostrar promedio JFPP:]
print("Promedio:", alumno1.mostrar_promedio())