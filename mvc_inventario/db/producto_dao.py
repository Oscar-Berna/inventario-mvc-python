"""
DAO - ProductoDAO
CRUD de productos + búsqueda por categoría y por nombre (RETO EXTRA).
Equivalente Java: inventario/db/ProductoDAO.java
"""

from db.conexion import obtener_conexion, cerrar_conexion
from model.producto import Producto


class ProductoDAO:

    # ── CREATE ──────────────────────────────────────────────────────────────

    def crear(self, producto: Producto) -> bool:
        """
        Equivalente Java:
            ps.setString(1, prod.getNombre());
            ps.setString(2, prod.getDescripcion());
            ps.setDouble(3, prod.getPrecio());    ← float en Python
            ps.setInt(4, prod.getCantidad());
            ps.setInt(5, prod.getCategoriaId());
        """
        conexion = obtener_conexion()
        if not conexion:
            return False
        try:
            cursor = conexion.cursor()
            sql = ("INSERT INTO productos "
                   "(nombre, descripcion, precio, cantidad, categoria_id) "
                   "VALUES (%s, %s, %s, %s, %s)")
            valores = (
                producto.nombre,
                producto.descripcion,
                producto.precio,
                producto.cantidad,
                producto.categoria_id
            )
            cursor.execute(sql, valores)
            conexion.commit()
            producto.id = cursor.lastrowid
            return True
        except Exception as e:
            conexion.rollback()
            print(f"Error al crear producto: {e}")
            return False
        finally:
            cerrar_conexion(conexion)

    # ── READ por id ─────────────────────────────────────────────────────────

    def obtener_por_id(self, id: int):
        conexion = obtener_conexion()
        if not conexion:
            return None
        try:
            cursor = conexion.cursor(dictionary=True)
            sql = ("SELECT id, nombre, descripcion, precio, cantidad, categoria_id "
                   "FROM productos WHERE id = %s")
            cursor.execute(sql, (id,))
            fila = cursor.fetchone()
            if fila:
                return Producto(
                    nombre=fila["nombre"],
                    descripcion=fila["descripcion"],
                    precio=float(fila["precio"]),
                    cantidad=fila["cantidad"],
                    categoria_id=fila["categoria_id"],
                    id=fila["id"]
                )
            return None
        except Exception as e:
            print(f"Error al obtener producto: {e}")
            return None
        finally:
            cerrar_conexion(conexion)

    # ── READ todos ───────────────────────────────────────────────────────────

    def obtener_todos(self) -> list:
        conexion = obtener_conexion()
        if not conexion:
            return []
        try:
            cursor = conexion.cursor(dictionary=True)
            sql = ("SELECT id, nombre, descripcion, precio, cantidad, categoria_id "
                   "FROM productos ORDER BY id")
            cursor.execute(sql)
            return [
                Producto(
                    nombre=f["nombre"],
                    descripcion=f["descripcion"],
                    precio=float(f["precio"]),
                    cantidad=f["cantidad"],
                    categoria_id=f["categoria_id"],
                    id=f["id"]
                )
                for f in cursor.fetchall()
            ]
        except Exception as e:
            print(f"Error al obtener productos: {e}")
            return []
        finally:
            cerrar_conexion(conexion)

    # ── READ por categoría ───────────────────────────────────────────────────

    def obtener_por_categoria(self, categoria_id: int) -> list:
        """Filtra productos por categoria_id."""
        conexion = obtener_conexion()
        if not conexion:
            return []
        try:
            cursor = conexion.cursor(dictionary=True)
            sql = ("SELECT id, nombre, descripcion, precio, cantidad, categoria_id "
                   "FROM productos WHERE categoria_id = %s ORDER BY id")
            cursor.execute(sql, (categoria_id,))
            return [
                Producto(
                    nombre=f["nombre"],
                    descripcion=f["descripcion"],
                    precio=float(f["precio"]),
                    cantidad=f["cantidad"],
                    categoria_id=f["categoria_id"],
                    id=f["id"]
                )
                for f in cursor.fetchall()
            ]
        except Exception as e:
            print(f"Error al obtener productos por categoría: {e}")
            return []
        finally:
            cerrar_conexion(conexion)

    # ── UPDATE ───────────────────────────────────────────────────────────────

    def actualizar(self, producto: Producto) -> bool:
        """
        EJERCICIO 3B — completado:
        Equivalente Java:
            ps.setString(1, prod.getNombre());
            ps.setString(2, prod.getDescripcion());
            ps.setDouble(3, prod.getPrecio());     ← setDouble en Java
            ps.setInt(4, prod.getCantidad());
            ps.setInt(5, prod.getCategoriaId());
            ps.setInt(6, prod.getId());            ← id ÚLTIMO (WHERE)
        """
        conexion = obtener_conexion()
        if not conexion:
            return False
        try:
            cursor = conexion.cursor()
            sql = ("UPDATE productos "
                   "SET nombre=%s, descripcion=%s, precio=%s, "
                   "cantidad=%s, categoria_id=%s "
                   "WHERE id=%s")
            valores = (
                producto.nombre,        # nombre
                producto.descripcion,   # descripcion
                producto.precio,        # precio  (float)
                producto.cantidad,      # cantidad
                producto.categoria_id,  # categoria_id (FK)
                producto.id             # id → ÚLTIMO (WHERE)
            )
            cursor.execute(sql, valores)
            conexion.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conexion.rollback()
            print(f"Error al actualizar producto: {e}")
            return False
        finally:
            cerrar_conexion(conexion)

    # ── DELETE ───────────────────────────────────────────────────────────────

    def eliminar(self, id: int) -> bool:
        conexion = obtener_conexion()
        if not conexion:
            return False
        try:
            cursor = conexion.cursor()
            sql = "DELETE FROM productos WHERE id=%s"
            cursor.execute(sql, (id,))
            conexion.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conexion.rollback()
            print(f"Error al eliminar producto: {e}")
            return False
        finally:
            cerrar_conexion(conexion)

    # ── RETO EXTRA ⭐ — buscar_por_nombre ────────────────────────────────────

    def buscar_por_nombre(self, termino: str) -> list:
        """
        Usa LIKE para búsqueda parcial. El JOIN trae el nombre de categoría.
        Equivalente Java: ps.setString(1, "%" + termino + "%");
        """
        conexion = obtener_conexion()
        if not conexion:
            return []
        try:
            cursor = conexion.cursor(dictionary=True)
            sql = """
                SELECT p.id, p.nombre, p.descripcion, p.precio,
                       p.cantidad, p.categoria_id,
                       c.nombre AS categoria
                FROM productos p
                JOIN categorias c ON p.categoria_id = c.id
                WHERE p.nombre LIKE %s
                ORDER BY p.nombre
            """
            cursor.execute(sql, ('%' + termino + '%',))
            return [
                Producto(
                    nombre=f["nombre"],
                    descripcion=f["descripcion"],
                    precio=float(f["precio"]),
                    cantidad=f["cantidad"],
                    categoria_id=f["categoria_id"],
                    id=f["id"],
                    categoria=f["categoria"]
                )
                for f in cursor.fetchall()
            ]
        except Exception as e:
            print(f"Error al buscar productos: {e}")
            return []
        finally:
            cerrar_conexion(conexion)
