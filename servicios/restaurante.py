from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    """Servicio encargado de administrar las colecciones de productos y usuarios."""
    
    def __init__(self) -> None:
        self.productos: list = []
        self.usuarios: list = []

    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.codigo) is not None:
            return False
        self.productos.append(producto)
        return True

    def buscar_producto(self, codigo: str) -> Producto | None:
        for p in self.productos:
            if p.codigo == codigo:
                return p
        return None

    def actualizar_producto(self, codigo: str, nombre: str, categoria: str, precio: float) -> bool:
        prod = self.buscar_producto(codigo)
        if prod:
            prod.nombre = nombre
            prod.categoria = categoria
            prod.precio = precio
            return True
        return False

    def eliminar_producto(self, codigo: str) -> bool:
        prod = self.buscar_producto(codigo)
        if prod:
            self.productos.remove(prod)
            return True
        return False

    def obtener_categorias(self) -> set:
        return {prod.categoria for prod in self.productos}

    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion) is not None:
            return False
        self.usuarios.append(usuario)
        return True

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        for u in self.usuarios:
            if u.identificacion == identificacion:
                return u
        return None