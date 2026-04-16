"""
DAO - CategoriaDAO
Ejecuta el SQL contra MariaDB. No sabe nada de la Vista ni del Controlador.
Equivalente Java: inventario/db/CategoriaDAO.java  (PreparedStatement + ?)
                  Python usa cursor.execute(sql, (valores,))  con  %s
"""

from db.conexion import obtener_conexion, cerrar_conexion
from model.categoria import Categoria


class CategoriaDAO:

    # ── CREATE ──────────────────────────────────────────────────────────────

    def crear(self, categoria: Categoria) -> bool:
        """
        Equivalente Java:
            ps.setString(1, cat.getNombre());
            ps.setString(2, cat.getDescripcion());
            ps.setBoolean(3, cat.isActiva());
            int filas = ps.executeUpdate();
            categoria.setId(rs.getInt(1));
        """
        conexion = obtener_conexion()
        if not conexion:
            return False
        try:
            cursor = conexion.cursor()
            sql = ("INSERT INTO categorias (nombre, descripcion, activa) "
                   "VALUES (%s, %s, %s)")
            valores = (categoria.nombre, categoria.descripcion, categoria.activa)
            cursor.execute(sql, valores)
            conexion.commit()                   # confirmar transacción
            categoria.id = cursor.lastrowid     # recuperar AUTO_INCREMENT
            return True
        except Exception as e:
            conexion.rollback()                 # revertir si hay error
            print(f"Error al crear categoría: {e}")
            return False
        finally:
            cerrar_conexion(conexion)           # SIEMPRE cerrar

    # ── READ por id ─────────────────────────────────────────────────────────

    def obtener_por_id(self, id: int):
        """
        Equivalente Java:
            ps.setInt(1, id);
            ResultSet rs = ps.executeQuery();
            if (rs.next()) return new Categoria(rs.getInt("id"), ...);
        """
        conexion = obtener_conexion()
        if not conexion:
            return None
        try:
            cursor = conexion.cursor(dictionary=True)
            sql = "SELECT id, nombre, descripcion, activa FROM categorias WHERE id = %s"
            cursor.execute(sql, (id,))
            fila = cursor.fetchone()
            if fila:
                return Categoria(
                    nombre=fila["nombre"],
                    descripcion=fila["descripcion"],
                    activa=bool(fila["activa"]),
                    id=fila["id"]
                )
            return None
        except Exception as e:
            print(f"Error al obtener categoría: {e}")
            return None
        finally:
            cerrar_conexion(conexion)

    # ── READ todas ───────────────────────────────────────────────────────────

    def obtener_todas(self) -> list:
        """
        Equivalente Java:
            List<Categoria> lista = new ArrayList<>();
            while (rs.next()) lista.add(new Categoria(...));
        """
        conexion = obtener_conexion()
        if not conexion:
            return []
        try:
            cursor = conexion.cursor(dictionary=True)
            sql = "SELECT id, nombre, descripcion, activa FROM categorias ORDER BY id"
            cursor.execute(sql)
            filas = cursor.fetchall()
            return [
                Categoria(
                    nombre=f["nombre"],
                    descripcion=f["descripcion"],
                    activa=bool(f["activa"]),
                    id=f["id"]
                )
                for f in filas
            ]
        except Exception as e:
            print(f"Error al obtener categorías: {e}")
            return []
        finally:
            cerrar_conexion(conexion)

    # ── UPDATE ───────────────────────────────────────────────────────────────

    def actualizar(self, categoria: Categoria) -> bool:
        """
        EJERCICIO 3A — completado:
        El id va DE ÚLTIMO porque corresponde al WHERE al final del SQL.
        Los %s se sustituyen en orden de izquierda a derecha.
        Equivalente Java:
            ps.setString(1, cat.getNombre());
            ps.setString(2, cat.getDescripcion());
            ps.setBoolean(3, cat.isActiva());
            ps.setInt(4, cat.getId());          ← id siempre al final (WHERE)
        """
        conexion = obtener_conexion()
        if not conexion:
            return False
        try:
            cursor = conexion.cursor()
            sql = ("UPDATE categorias "
                   "SET nombre=%s, descripcion=%s, activa=%s "
                   "WHERE id=%s")
            valores = (
                categoria.nombre,       # nombre
                categoria.descripcion,  # descripcion
                categoria.activa,       # activa
                categoria.id            # id → va ÚLTIMO (WHERE)
            )
            cursor.execute(sql, valores)
            conexion.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conexion.rollback()
            print(f"Error al actualizar categoría: {e}")
            return False
        finally:
            cerrar_conexion(conexion)

    # ── DELETE ───────────────────────────────────────────────────────────────

    def eliminar(self, id: int) -> bool:
        """
        MariaDB rechazará el DELETE si existen productos con esa categoria_id
        (INTEGRIDAD REFERENCIAL → error de FK).
        """
        conexion = obtener_conexion()
        if not conexion:
            return False
        try:
            cursor = conexion.cursor()
            sql = "DELETE FROM categorias WHERE id=%s"
            cursor.execute(sql, (id,))
            conexion.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conexion.rollback()
            print(f"Error al eliminar categoría: {e}")
            return False
        finally:
            cerrar_conexion(conexion)
