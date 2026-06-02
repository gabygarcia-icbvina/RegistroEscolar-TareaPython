from abc import ABC, abstractmethod
from random import choices
import sqlite3
# Import libraries

class AlumnoRegisterError(Exception):
    pass

class NotMainFileError(Exception):
    pass

if __name__ == "__main__":
    raise NotMainFileError("Youy cannot execute this file as a main one!")

class Alumno(ABC):
    
    def __init__(self, entry_data: dict[str, str] | None = None):   
        self.complete_register = False
        if entry_data is not None:
            self.registrar_info(entry_data)
            self._check_register()
    
    def registrar_info(self, entry_data : dict[str, str]):
        # Use 'cursor.execute("command")' to execute sql cmds
        connection = sqlite3.connect("./db/data.db")
        cursor = connection.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
                       nombre VARCHAR,
                       apellido VARCHAR,
                       curso VARCHAR,
                       notas FLOAT,
                       nombre_apoderado VARCHAR,
                       contacto_apoderado VARCHAR,
                       faltas INT,
                       anotaciones_positivas INT,
                       anotaciones_negativas INT
                    );
                    """)
        cursor.execute(
            "INSERT INTO estudiantes VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            [
                entry_data["nombre"],
                entry_data["apellido"],
                entry_data["curso"],
                float(entry_data["notas"]),
                entry_data["nombre_apoderado"],
                entry_data["contacto_apoderado"],
                int(entry_data["faltas"]),
                int(entry_data["anotaciones_positivas"]),
                int(entry_data["anotaciones_negativas"])
            ]
        )
        connection.commit()
        connection.close()
        self.complete_register = True

    @abstractmethod

    def buscar_info(self, entry_data: dict[str, str]):
        connection = sqlite3.connect("./db/data.db")
        cursor = connection.cursor()
        cursor.execute(
            "SELECT * FROM estudiantes WHERE nombre = ? AND apellido = ? AND curso = ?",
            [entry_data["nombre"], entry_data["apellido"], entry_data["curso"]]
        )
        rows = cursor.fetchall()
        connection.close()
        for row in rows:
            print(row)

    def _check_register(self):
        if not self.complete_register:
            raise AlumnoRegisterError("El registro no ha sido completado!")