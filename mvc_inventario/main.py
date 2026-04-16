"""
PUNTO DE ENTRADA
Equivalente Java: public static void main(String[] args) en Main.java
"""

from controller.inventario_controller import InventarioController


if __name__ == '__main__':
    print("╔═════════════════════════════════════════════════╗")
    print("║  Iniciando Sistema de Inventario MVC - Python  ║")
    print("║  Universidad Distrital - Programación Multinivel║")
    print("╚═════════════════════════════════════════════════╝\n")

    controller = InventarioController()
    controller.iniciar()
