"""
MODELO - Producto
Representa los datos de un producto. Tiene FK a Categoria (categoria_id).
Equivalente Java: inventario/model/Producto.java
"""


class Producto:
    """
    El atributo categoria_id (int) es la clave foránea.
    El atributo categoria (str, opcional) solo se usa para mostrar en la Vista;
    NO se persiste en la BD — se trae vía JOIN cuando es necesario.
    """

    def __init__(self, nombre: str, descripcion: str, precio: float,
                 cantidad: int, categoria_id: int, id: int = None,
                 categoria: str = None):
        self.id = id
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.cantidad = cantidad
        self.categoria_id = categoria_id
        self.categoria = categoria   # solo para mostrar (viene de JOIN)

    # ---------- setters con validación ----------

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str):
        if valor and valor.strip():
            self.__nombre = valor.strip()

    @property
    def descripcion(self):
        return self.__descripcion

    @descripcion.setter
    def descripcion(self, valor: str):
        if valor and valor.strip():
            self.__descripcion = valor.strip()

    @property
    def precio(self):
        return self.__precio

    @precio.setter
    def precio(self, valor: float):
        if float(valor) > 0:
            self.__precio = float(valor)

    @property
    def cantidad(self):
        return self.__cantidad

    @cantidad.setter
    def cantidad(self, valor: int):
        if int(valor) >= 0:
            self.__cantidad = int(valor)

    # ---------- representación ----------

    def __str__(self):
        return (f"Producto{{id={self.id}, nombre='{self.nombre}', "
                f"descripcion='{self.descripcion}', precio={self.precio:.2f}, "
                f"cantidad={self.cantidad}, categoria_id={self.categoria_id}}}")
