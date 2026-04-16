"""
CONTROLADOR - InventarioController
Director de orquesta: recibe eventos de la Vista, llama al DAO,
construye Modelos y devuelve resultados a la Vista.
NO escribe SQL. NO hace print() directamente.
Equivalente Java: inventario/controller/InventarioController.java
"""

from model.categoria import Categoria
from model.producto import Producto
from db.categoria_dao import CategoriaDAO
from db.producto_dao import ProductoDAO
from view.inventario_view import InventarioView


class InventarioController:

    def __init__(self):
        # Equivalente Java:
        #   private final CategoriaDAO categoriaDAO = new CategoriaDAO();
        self.categoria_dao = CategoriaDAO()
        self.producto_dao  = ProductoDAO()
        self.view          = InventarioView()

    # ── PUNTO DE ENTRADA ─────────────────────────────────────────────────────

    def iniciar(self):
        """
        Equivalente Java: public void iniciar()  con  do { ... } while (opcion != 3)
        En Python usamos while True + break.
        """
        while True:
            opcion = self.view.mostrar_menu()
            if opcion == 1:
                self._gestionar_categorias()
            elif opcion == 2:
                self._gestionar_productos()
            elif opcion == 3:
                print("👋 ¡Hasta luego!")
                break
            else:
                self.view.mostrar_error("Opción no válida")

    # ── GESTIÓN DE CATEGORÍAS ────────────────────────────────────────────────

    def _gestionar_categorias(self):
        while True:
            opcion = self.view.mostrar_menu_categorias()
            if opcion == 1:
                self._crear_categoria()
            elif opcion == 2:
                self._listar_categorias()
            elif opcion == 3:
                self._actualizar_categoria()
            elif opcion == 4:
                self._eliminar_categoria()
            elif opcion == 5:
                break
            else:
                self.view.mostrar_error("Opción no válida")

    def _crear_categoria(self):
        datos = self.view.pedir_datos_categoria()
        cat   = Categoria(
            nombre=datos["nombre"],
            descripcion=datos["descripcion"],
            activa=datos["activa"]
        )
        if self.categoria_dao.crear(cat):
            self.view.mostrar_exito(f"Categoría creada con ID: {cat.id}")
        else:
            self.view.mostrar_error("No se pudo crear la categoría")
        self.view.pausa()

    def _listar_categorias(self):
        categorias = self.categoria_dao.obtener_todas()
        self.view.mostrar_categorias(categorias)
        self.view.pausa()

    def _actualizar_categoria(self):
        """
        EJERCICIO 4A — completado:
        1. Mostrar lista para que el usuario vea los IDs.
        2. Pedir el id de la categoría a modificar.
        3. Recuperar el objeto de la BD.
        4. Si no existe → mostrar error y salir.
        5. Pedir nuevos datos.
        6. Asignar datos al objeto y llamar al DAO.
        """
        self._listar_categorias()
        id_cat = self.view.pedir_id("categoría a actualizar")
        if id_cat == -1:
            return

        categoria = self.categoria_dao.obtener_por_id(id_cat)
        if not categoria:
            self.view.mostrar_error("Categoría no encontrada")
            self.view.pausa()
            return

        datos = self.view.pedir_datos_categoria()
        categoria.nombre      = datos["nombre"]
        categoria.descripcion = datos["descripcion"]
        categoria.activa      = datos["activa"]

        if self.categoria_dao.actualizar(categoria):
            self.view.mostrar_exito("Categoría actualizada")
        else:
            self.view.mostrar_error("No se pudo actualizar la categoría")
        self.view.pausa()

    def _eliminar_categoria(self):
        self._listar_categorias()
        id_cat = self.view.pedir_id("categoría a eliminar")
        if id_cat == -1:
            return

        categoria = self.categoria_dao.obtener_por_id(id_cat)
        if not categoria:
            self.view.mostrar_error("Categoría no encontrada")
            self.view.pausa()
            return

        if self.categoria_dao.eliminar(id_cat):
            self.view.mostrar_exito("Categoría eliminada")
        else:
            self.view.mostrar_error(
                "No se pudo eliminar — ¿tiene productos asociados? "
                "(INTEGRIDAD REFERENCIAL: MariaDB protege la FK)"
            )
        self.view.pausa()

    # ── GESTIÓN DE PRODUCTOS ─────────────────────────────────────────────────

    def _gestionar_productos(self):
        while True:
            opcion = self.view.mostrar_menu_productos()
            if opcion == 1:
                self._crear_producto()
            elif opcion == 2:
                self._listar_productos()
            elif opcion == 3:
                self._actualizar_producto()
            elif opcion == 4:
                self._eliminar_producto()
            elif opcion == 5:
                self._buscar_por_nombre()
            elif opcion == 6:
                break
            else:
                self.view.mostrar_error("Opción no válida")

    def _crear_producto(self):
        cats = self.categoria_dao.obtener_todas()
        if not cats:
            self.view.mostrar_error("Debes crear al menos una categoría primero")
            self.view.pausa()
            return

        datos = self.view.pedir_datos_producto(cats)
        if datos is None:
            self.view.pausa()
            return

        prod = Producto(
            nombre=datos["nombre"],
            descripcion=datos["descripcion"],
            precio=datos["precio"],
            cantidad=datos["cantidad"],
            categoria_id=datos["categoria_id"]
        )
        if self.producto_dao.crear(prod):
            self.view.mostrar_exito(f"Producto creado con ID: {prod.id}")
        else:
            self.view.mostrar_error("No se pudo crear el producto")
        self.view.pausa()

    def _listar_productos(self):
        productos = self.producto_dao.obtener_todos()
        self.view.mostrar_productos(productos)
        self.view.pausa()

    def _actualizar_producto(self):
        """
        EJERCICIO 4B — completado:
        Diferencia con _actualizar_categoria():
        - Usa ProductoDAO en lugar de CategoriaDAO.
        - Necesita cargar también la lista de categorías para el formulario.
        - Asigna 5 campos en vez de 3 (precio y cantidad requieren conversión numérica).
        """
        self._listar_productos()
        id_prod = self.view.pedir_id("producto a actualizar")
        if id_prod == -1:
            return

        prod = self.producto_dao.obtener_por_id(id_prod)
        if not prod:
            self.view.mostrar_error("Producto no encontrado")
            self.view.pausa()
            return

        cats  = self.categoria_dao.obtener_todas()
        datos = self.view.pedir_datos_producto(cats)
        if datos is None:
            self.view.pausa()
            return

        prod.nombre       = datos["nombre"]
        prod.descripcion  = datos["descripcion"]
        prod.precio       = datos["precio"]
        prod.cantidad     = datos["cantidad"]
        prod.categoria_id = datos["categoria_id"]

        if self.producto_dao.actualizar(prod):
            self.view.mostrar_exito("Producto actualizado")
        else:
            self.view.mostrar_error("No se pudo actualizar el producto")
        self.view.pausa()

    def _eliminar_producto(self):
        self._listar_productos()
        id_prod = self.view.pedir_id("producto a eliminar")
        if id_prod == -1:
            return

        prod = self.producto_dao.obtener_por_id(id_prod)
        if not prod:
            self.view.mostrar_error("Producto no encontrado")
            self.view.pausa()
            return

        if self.producto_dao.eliminar(id_prod):
            self.view.mostrar_exito("Producto eliminado")
        else:
            self.view.mostrar_error("No se pudo eliminar el producto")
        self.view.pausa()

    def _buscar_por_nombre(self):
        """RETO EXTRA ⭐ — búsqueda con LIKE desde el Controlador."""
        termino   = self.view.pedir_termino()
        productos = self.producto_dao.buscar_por_nombre(termino)
        if not productos:
            self.view.mostrar_error(f"No se encontraron productos con '{termino}'")
        else:
            self.view.mostrar_productos(productos)
        self.view.pausa()
