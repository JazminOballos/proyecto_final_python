from db import conectar
import sqlite3

def agregar_producto():
    print("\n--- AGREGAR PRODUCTO ---")

    try:
        nombre = input("Ingrese el nombre del producto: ").strip()

        if not nombre:
            print("Error: el nombre no puede estar vacío.")
            return

        descripcion = input("Ingrese la descripción: ")

        cantidad = int(input("Ingrese la cantidad: "))

        if cantidad < 0:
            print("Error: la cantidad no puede ser negativa.")
            return

        precio = float(input("Ingrese el precio: "))

        if precio < 0:
            print("Error: el precio no puede ser negativo.")
            return

        categoria = input("Ingrese la categoría: ")

        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?, ?, ?, ?, ?)
        """, (nombre, descripcion, cantidad, precio, categoria))

        conexion.commit()
        print("¡Producto agregado correctamente!")

    except ValueError:
        print("Error: debe ingresar números válidos en cantidad y precio.")

    except sqlite3.Error as error:
        print("Error al agregar el producto:", error)

    finally:
        if 'conexion' in locals():
            conexion.close()

# agregar_producto()

def mostrar_productos():
    print("\n--- LISTADO DE PRODUCTOS ---")

    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("SELECT * FROM productos")

        productos = cursor.fetchall()

        if productos:
            for producto in productos:
                print(producto)
        else:
            print("No hay productos registrados.")

    except sqlite3.Error as error:
        print("Error al mostrar los productos:", error)

    finally:
        conexion.close()

# mostrar_productos()

def actualizar_producto():
    print("\n--- ACTUALIZAR PRODUCTO ---")

    try:
        conexion = conectar()
        cursor = conexion.cursor()

        id_producto = int(input("Ingrese el ID del producto que desea actualizar: "))

        cursor.execute(
            "SELECT * FROM productos WHERE id = ?",
            (id_producto,)
        )

        producto = cursor.fetchone()

        if producto:
            print("Producto encontrado:", producto)

            nombre = input("Nuevo nombre: ")
            descripcion = input("Nueva descripción: ")
            cantidad = int(input("Nueva cantidad: "))
            precio = float(input("Nuevo precio: "))
            categoria = input("Nueva categoría: ")

            cursor.execute("""
                UPDATE productos
                SET nombre = ?, descripcion = ?, cantidad = ?,
                    precio = ?, categoria = ?
                WHERE id = ?
            """, (nombre, descripcion, cantidad, precio, categoria, id_producto))

            conexion.commit()
            print("¡Producto actualizado correctamente!")

        else:
            print("No se encontró un producto con ese ID.")

    except ValueError:
        print("Error: debe ingresar un ID, cantidad y precio válidos.")

    except sqlite3.Error as error:
        print("Error al actualizar el producto:", error)

    finally:
        conexion.close()

# actualizar_producto()

def eliminar_producto():
    print("\n--- ELIMINAR PRODUCTO ---")

    try:
        conexion = conectar()
        cursor = conexion.cursor()

        id_producto = int(input("Ingrese el ID del producto que desea eliminar: "))

        cursor.execute(
            "SELECT * FROM productos WHERE id = ?",
            (id_producto,)
        )

        producto = cursor.fetchone()

        if producto:
            print("Producto encontrado:", producto)

            confirmacion = input("¿Está seguro que desea eliminarlo? (s/n): ")

            if confirmacion.lower() == "s":
                cursor.execute(
                    "DELETE FROM productos WHERE id = ?",
                    (id_producto,)
                )

                conexion.commit()
                print("¡Producto eliminado correctamente!")
            else:
                print("Eliminación cancelada.")

        else:
            print("No se encontró un producto con ese ID.")

    except ValueError:
        print("Error: debe ingresar un ID válido.")

    except sqlite3.Error as error:
        print("Error al eliminar el producto:", error)

    finally:
        conexion.close()

# eliminar_producto()