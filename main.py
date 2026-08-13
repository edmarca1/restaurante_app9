from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante

OPCIONES_MENU = (
    "Registrar producto",
    "Buscar producto",
    "Actualizar producto",
    "Eliminar producto",
    "Listar productos",
    "Registrar usuario",
    "Listar usuarios",
    "Mostrar categorías",
    "Salir"
)

def mostrar_menu() -> None:
    print("\n===============================")
    print("     SISTEMA DE RESTAURANTE    ")
    print("===============================")
    for i, opcion in enumerate(OPCIONES_MENU, 1):
        print(f"{i}. {opcion}")
    print("-------------------------------")

def opcion_registrar_producto(rest: Restaurante) -> None:
    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()
    
    try:
        precio = float(input("Precio: "))
        if precio <= 0:
            print("El precio debe ser un número positivo.")
            return
        
        prod = Producto(codigo, nombre, categoria, precio)
        if rest.registrar_producto(prod):
            print("Producto registrado correctamente.")
        else:
            print("Error: Ya existe un producto registrado con ese código.")
    except ValueError:
        print("Error: Ingrese un valor numérico válido para el precio.")

def opcion_buscar_producto(rest: Restaurante) -> None:
    codigo = input("Ingrese el código del producto: ").strip()
    prod = rest.buscar_producto(codigo)
    if prod:
        print("\nProducto encontrado:")
        print(prod)
    else:
        print("No se encontró ningún producto con ese código.")

def opcion_actualizar_producto(rest: Restaurante) -> None:
    codigo = input("Código del producto a actualizar: ").strip()
    if rest.buscar_producto(codigo) is None:
        print("Error: El producto no existe.")
        return

    nombre = input("Nuevo nombre: ").strip()
    categoria = input("Nueva categoría: ").strip()
    try:
        precio = float(input("Nuevo precio: "))
        if rest.actualizar_producto(codigo, nombre, categoria, precio):
            print("Producto actualizado exitosamente.")
    except ValueError:
        print("Error: El precio debe ser un número válido.")

def opcion_eliminar_producto(rest: Restaurante) -> None:
    codigo = input("Código del producto a eliminar: ").strip()
    if rest.eliminar_producto(codigo):
        print("Producto eliminado correctamente.")
    else:
        print("Error: No existe un producto con ese código.")

def opcion_listar_productos(rest: Restaurante) -> None:
    if not rest.productos:
        print("No hay productos registrados en el sistema.")
        return
    print("\n--- Lista de Productos ---")
    for p in rest.productos:
        print(p)

def opcion_registrar_usuario(rest: Restaurante) -> None:
    ident = input("Identificación / Cédula: ").strip()
    nombre = input("Nombre completo: ").strip()
    correo = input("Correo electrónico: ").strip()

    user = Usuario(ident, nombre, correo)
    if rest.registrar_usuario(user):
        print("Usuario registrado correctamente.")
    else:
        print("Error: Ya existe un usuario con esa identificación.")

def opcion_listar_usuarios(rest: Restaurante) -> None:
    if not rest.usuarios:
        print("No hay usuarios registrados en el sistema.")
        return
    print("\n--- Lista de Usuarios ---")
    for u in rest.usuarios:
        print(u)

def opcion_mostrar_categorias(rest: Restaurante) -> None:
    cats = rest.obtener_categorias()
    if not cats:
        print("No hay categorías registradas.")
        return
    print("\nCategorías disponibles (sin duplicados):")
    for c in cats:
        print(f"- {c}")

def main():
    restaurante = Restaurante()
    
    acciones = {
        "1": opcion_registrar_producto,
        "2": opcion_buscar_producto,
        "3": opcion_actualizar_producto,
        "4": opcion_eliminar_producto,
        "5": opcion_listar_productos,
        "6": opcion_registrar_usuario,
        "7": opcion_listar_usuarios,
        "8": opcion_mostrar_categorias
    }

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-9): ").strip()
        
        if opcion == "9":
            print("Saliendo del programa...")
            break
        elif opcion in acciones:
            acciones[opcion](restaurante)
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    main()