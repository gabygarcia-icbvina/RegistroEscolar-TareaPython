import os
import sqlite3
from time import sleep
from colorama import Fore
from tools import dbHandling as db

def clear() -> None:
    os.system("cls" if os.name == 'nt' else "clear")

TITLE = """
.d8888.  .o88b. db   db  .d88b.   .d88b.  db        .o88b. db      d888888b 
88'  YP d8P  Y8 88   88 .8P  Y8. .8P  Y8. 88        d8P  Y8 88        `88'   
`8bo.   8P      88ooo88 88    88 88    88 88        8P      88         88    
  `Y8b. 8b      88~~~88 88    88 88    88 88        8b      88         88    
db   8D Y8b  d8 88   88 `8b  d8' `8b  d8' 88booo.   Y8b  d8 88booo.   .88.   
`8888Y'  `Y88P' YP   YP  `Y88P'   `Y88P'  Y88888P   `Y88P' Y88888P Y888888P """

class SchoolCLI(db.Alumno):
    def __init__(self, entry_data = None):
        super().__init__(entry_data)
    
    def buscar_info(self, entry_data):
        connection = sqlite3.connect("./db/data.db")
        cursor = connection.cursor()
        cursor.execute(
            "SELECT * FROM estudiantes WHERE nombre = ? AND apellido = ? AND curso = ?",
            [entry_data["nombre"], entry_data["apellido"], entry_data["curso"]]
        )
        rows = cursor.fetchall()
        connection.close()
        for row in rows:
            print(Fore.LIGHTMAGENTA_EX + str(row))

ICBVina = SchoolCLI()

def registerStudent():
    print(Fore.YELLOW + "Warning: Type 'cancelar' to stop and go to the menu")
    
    nombre = input(Fore.MAGENTA + "Name -> ")
    if nombre.lower() == 'cancelar':
        exit(0)
    apellido = input(Fore.MAGENTA + "Last Name -> ")
    if apellido.lower() == 'cancelar':
        exit(0)
    curso = input(Fore.MAGENTA + "Class -> ")
    if curso.lower() == 'cancelar':
        exit(0)
    notas = input(Fore.MAGENTA + "Grades -> ")
    if notas.lower() == 'cancelar':
        exit(0)
    nombre_apoderado = input(Fore.MAGENTA + "Tutor Name -> ")
    if nombre_apoderado.lower() == 'cancelar':
        exit(0)
    contacto_apoderado = input(Fore.MAGENTA + "Tutor Contact -> ")
    if contacto_apoderado.lower() == 'cancelar':
        exit(0)
    faltas = input(Fore.MAGENTA + "Missing Classes -> ")
    if faltas.lower() == 'cancelar':
        exit(0)
    anotaciones_positivas = input(Fore.MAGENTA + "Good Notes -> ")
    if anotaciones_positivas.lower() == 'cancelar':
        exit(0)
    anotaciones_negativas = input(Fore.MAGENTA + "Bad Notes -> ")
    if anotaciones_negativas.lower() == 'cancelar':
        exit(0)

    ICBVina.registrar_info({
        "nombre": nombre,
        "apellido" : apellido,
        "curso" : curso,
        "notas": notas,
        "nombre_apoderado" : nombre_apoderado,
        "contacto_apoderado" : contacto_apoderado,
        "faltas" : faltas,
        "anotaciones_positivas" : anotaciones_positivas,
        "anotaciones_negativas" : anotaciones_negativas
    })

    print(Fore.GREEN + "Info Submited With Success!")

def searchStudent():
    print(Fore.YELLOW + "Warning: Type 'cancelar' to stop and go to the menu")
    nombre = input(Fore.MAGENTA + "Name -> ")
    if nombre.lower() == 'cancelar':
        exit(0)
    apellido = input(Fore.MAGENTA + "Last Name -> ")
    if apellido.lower() == 'cancelar':
        exit(0)
    curso = input(Fore.MAGENTA + "Class -> ")
    if curso.lower() == 'cancelar':
        exit(0)


    print(Fore.GREEN + "Sending info...")
    ICBVina.buscar_info({
        "nombre": nombre,
        "apellido": apellido,
        "curso": curso
    })


def showMenu() -> None:
    clear()
    print(Fore.CYAN + TITLE)
    print(Fore.LIGHTBLUE_EX + "The only Terminal Client that a School Database Needs!")
    print("\n\n")
    print(Fore.GREEN + "(00) EXIT")
    print(Fore.GREEN + "(01) SEARCH A STUDENT")
    print(Fore.GREEN + "(02) REGISTER A STUDENT")
    print("\n")
    choice = input(Fore.LIGHTYELLOW_EX + " (Type the numbers to access to the options) -> ")

    if choice == '01' or choice == '1':
        clear()
        print(Fore.MAGENTA + "Ok... Type the info")
        searchStudent()
    elif choice == '02' or choice == '2':
        clear()
        print(Fore.MAGENTA + "Ok... Type the info")
        registerStudent()
    elif choice == '00' or choice == '0':
        clear()
        print(Fore.LIGHTRED_EX + "Thanks for using SCHOOL CLI!")
        exit(0)
    else:
        print(Fore.RED + "That wasn't an option!")
        sleep(2.9)
        main()

def main() -> None:
    showMenu()

if __name__ == "__main__":
    main()