"""
VISTA - InventarioView
Solo muestra datos (print) y captura entradas (input).
NO calcula, NO ejecuta SQL, NO valida reglas de negocio.
Equivalente Java: inventario/view/InventarioView.java  (Scanner + System.out.printf)
"""


class InventarioView:

    # ── MENÚS ────────────────────────────────────────────────────────────────

    def mostrar_menu(self) -> int:
        print("\n╔════════════════════════════════════════╗")
        print("║     SISTEMA DE INVENTARIO - MVC        ║")
        print("╚════════════════════════════════════════╝")
        print("1. Gestionar Categorías")
        print("2. Gestionar Productos")
        print("3. Salir")
        try:
            return int(input("Elige opción: ").strip())
        except ValueError:
            print("❌ Entrada inválida. Intenta de nuevo.")
            return -1

    def mostrar_menu_categorias(self) -> int:
        print("\n─ GESTIÓN DE CATEGORÍAS ─")
        print("1. Crear categoría")
        print("2. Listar categorías")
        print("3. Actualizar categoría")
        print("4. Eliminar categoría")
        print("5. Volver")
        try:
            return int(input("Elige opción: ").strip())
        except ValueError:
            return -1

    def mostrar_menu_productos(self) -> int:
        print("\n─ GESTIÓN DE PRODUCTOS ─")
        print("1. Crear producto")
        print("2. Listar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Buscar por nombre  ⭐")
        print("6. Volver")
        try:
            return int(input("Elige opción: ").strip())
        except ValueError:
            return -1

    # ── CATEGORÍAS ───────────────────────────────────────────────────────────

    def pedir_datos_categoria(self) -> dict:
        """
        Equivalente Java: pedirDatosCategoria() → String[]
        Devuelve dict para mayor claridad.
        """
        nombre      = input("Nombre: ").strip()
        descripcion = input("Descripción: ").strip()
        activa_str  = input("¿Activa? (s/n): ").strip().lower()
        activa      = activa_str in ("s", "si", "sí", "true", "1")
        return {"nombre": nombre, "descripcion": descripcion, "activa": activa}

    def mostrar_categorias(self, categorias: list):
        """
        EJERCICIO 4A — completado:
        El operador :< alinea el texto a la IZQUIERDA con el ancho indicado.
        (En Java: %-5d  %-20s etc.)
        Se usaría :> para alinear a la derecha (p.ej. números monetarios).
        """
        if not categorias:
            print("❌ No hay categorías registradas.")
            return

        print("\n╔════════════════════════════════════════════════════════════╗")
        print("║                      CATEGORÍAS                            ║")
        print("╠════════════════════════════════════════════════════════════╣")
        print(f"{'ID':<5} {'NOMBRE':<20} {'ESTADO':<10} {'DESCRIPCIÓN'}")
        print("╠════════════════════════════════════════════════════════════╣")

        for cat in categorias:
            estado = 'Activa' if cat.activa else 'Inactiva'
            # :< = alineado a la izquierda  (equivalente a %-5d, %-20s en printf)
            print(f"{cat.id:<5} {cat.nombre:<20} {estado:<10} {cat.descripcion}")

        print("╚════════════════════════════════════════════════════════════╝")

    # ── PRODUCTOS ────────────────────────────────────────────────────────────

    def pedir_datos_producto(self, categorias: list) -> dict:
        """
        Equivalente Java: pedirDatosProducto(List<Categoria>) → String[]
        Muestra las categorías disponibles antes de pedir el ID.
        """
        nombre      = input("Nombre: ").strip()
        descripcion = input("Descripción: ").strip()

        try:
            precio   = float(input("Precio: ").strip())
            cantidad = int(input("Cantidad: ").strip())
        except ValueError:
            print("❌ Precio o cantidad inválidos.")
            return None

        print("─ Categorías disponibles ─")
        for cat in categorias:
            print(f"  {cat.id}. {cat.nombre}")

        try:
            categoria_id = int(input("ID de categoría: ").strip())
        except ValueError:
            print("❌ ID de categoría inválido.")
            return None

        return {
            "nombre": nombre,
            "descripcion": descripcion,
            "precio": precio,
            "cantidad": cantidad,
            "categoria_id": categoria_id
        }

    def mostrar_productos(self, productos: list):
        if not productos:
            print("❌ No hay productos registrados.")
            return

        print("\n╔════════════════════════════════════════════════════════════════╗")
        print("║                        PRODUCTOS                               ║")
        print("╠════════════════════════════════════════════════════════════════╣")
        print(f"{'ID':<5} {'NOMBRE':<20} {'PRECIO':<12} {'CANT.':<8} {'DESCRIPCIÓN'}")
        print("╠════════════════════════════════════════════════════════════════╣")

        for prod in productos:
            precio_fmt = f"${prod.precio:.2f}"
            print(f"{prod.id:<5} {prod.nombre:<20} {precio_fmt:<12} {prod.cantidad:<8} {prod.descripcion}")

        print("╚════════════════════════════════════════════════════════════════╝")

    # ── UTILIDADES ───────────────────────────────────────────────────────────

    def pedir_id(self, entidad: str) -> int:
        """Equivalente Java: pedirId(String entidad)  →  Integer.parseInt(...)"""
        try:
            return int(input(f"ID del/de la {entidad} a buscar: ").strip())
        except ValueError:
            print("❌ ID inválido.")
            return -1

    def pedir_termino(self) -> str:
        return input("Término de búsqueda: ").strip()

    def mostrar_exito(self, mensaje: str):
        print(f"✅ {mensaje}")

    def mostrar_error(self, mensaje: str):
        print(f"❌ {mensaje}")

    def pausa(self):
        input("\nPresiona Enter para continuar...")
