# Sistema de Gestión de Inventario

Proyecto final desarrollado en Python para implementar un sistema de gestión de inventario utilizando SQLite3 como base de datos.

## Descripción

El sistema permite administrar productos mediante las cuatro operaciones CRUD (Create, Read, Update, Delete), desde un menú interactivo ejecutado en la terminal.

## Tecnologías utilizadas

- Python 3
- SQLite3
- Git
- GitHub
- Visual Studio Code

## Funcionalidades

- **Agregar productos:** registrar nuevos productos en la base de datos.
- **Mostrar productos:** consultar los productos registrados.
- **Actualizar productos:** modificar la información de un producto existente mediante su ID.
- **Eliminar productos:** eliminar productos con confirmación previa.
- **Validaciones:** controlar datos obligatorios y valores numéricos.
- **Manejo de errores:** gestionar excepciones durante las operaciones con la base de datos.

## Estructura del proyecto

```text
proyecto_final_python/
│
├── main.py
├── crud.py
├── db.py
├── inventario.db
└── .gitignore
```

## Instalación y ejecución

1. Clonar el repositorio:

```bash
git clone https://github.com/JazminOballos/proyecto_final_python.git
```

2. Ingresar a la carpeta:

```bash
cd proyecto_final_python
```

3. Ejecutar el programa:

```bash
python main.py
```

No requiere instalar SQLite3 ni librerías externas adicionales, ya que utiliza el módulo `sqlite3` incluido en Python.

## Objetivo académico

Proyecto realizado como entrega final del curso de Python, con el objetivo de aplicar funciones, modularización, manejo de excepciones, consultas SQL y persistencia de datos mediante SQLite3.

---

**Autora:** Jazmín Oballos  
**Repositorio:** [proyecto_final_python](https://github.com/JazminOballos/proyecto_final_python)
