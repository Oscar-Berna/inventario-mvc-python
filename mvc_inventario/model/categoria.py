"""
MODELO - Categoria
Representa los datos de una categoría. No sabe nada de BD ni de pantalla.
Equivalente Java: inventario/model/Categoria.java
"""


class Categoria:
    """POJO equivalente: clase con atributos privados + validaciones en setters."""

    def __init__(self, nombre: str, descripcion: str, activa: bool, id: int = None):
        """
        Constructor único (Python no requiere sobrecarga).
        id=None cuando se va a insertar (BD aún no asigna AUTO_INCREMENT).
        id=<entero> cuando se recupera de la BD.
        """
        self.id = id                    # int | None
        self.nombre = nombre            # str
        self.descripcion = descripcion  # str
        self.activa = activa            # bool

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
    def activa(self):
        return self.__activa

    @activa.setter
    def activa(self, valor: bool):
        self.__activa = bool(valor)

    # ---------- representación ----------

    def __str__(self):
        estado = 'Activa' if self.activa else 'Inactiva'
        return (f"Categoria{{id={self.id}, nombre='{self.nombre}', "
                f"descripcion='{self.descripcion}', activa={estado}}}")
