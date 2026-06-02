# Programa de estudiantes en base de datos

Este proyecto es una aplicación de consola para registrar y buscar estudiantes en una base de datos SQLite.

## Qué hace
- Registra estudiantes con: nombre, apellido, curso, notas, apoderado, contacto, faltas y anotaciones.
- Busca estudiantes por nombre, apellido y curso.

## Requisitos
- Python 3.11 o superior
- Paquete: `colorama`

## Cómo usar
1. Instala dependencias:
   ```bash
   pip install -r requirements.txt
   ```
2. Ejecuta la aplicación:
   ```bash
   python main.py
   ```
3. Sigue las opciones del menú para buscar o registrar estudiantes.

## Estructura básica
- `main.py`: programa principal
- `tools/dbHandling.py`: lógica de base de datos SQLite
- `db/data.db`: archivo de base de datos (se crea automáticamente)

## Nota
El programa usa una base de datos local y funciona desde la terminal.

Hecho por Gaby García & Noa Ramirez