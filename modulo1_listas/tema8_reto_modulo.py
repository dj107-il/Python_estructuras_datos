# ||==============================||
# ||    Gestión de Inventario     ||
# ||==============================||

# Inventario: [nombre, cantidad, precio]
inventario = [
    ["Laptop", 5, 2500],
    ["Mouse", 20, 50],
    ["Teclado", 10, 120]
]


def actualizar_precio(nombre, nuevo_precio):
    # Modificar el precio de un producto.
    for producto in inventario:
        if producto[0].lower() == nombre.lower():
            producto[2] = nuevo_precio
            print(f"Precio de {nombre} actualizado a ${nuevo_precio}.")
            return

    print("Producto no encontrado.")


def registrar_venta(nombre, cantidad):
    # Descuenta el stock si hay suficiente.
    for producto in inventario:
        if producto[0].lower() == nombre.lower():

            if producto[1] >= cantidad:
                producto[1] -= cantidad
                print(f"Venta registrada: {cantidad} {nombre}(s).")
            else:
                print("Stock insuficiente.")

            return

    print("Producto no encontrado.")


def añadir_producto(nombre, cantidad, precio):
    # Añade un producto o actualiza su stock.

    for producto in inventario:
        if producto[0].lower() == nombre.lower():
            producto[1] += cantidad
            print(f"Stock actualizado para {nombre}.")
            return

    inventario.append([nombre, cantidad, precio])
    print(f"Producto {nombre} agregado al inventario.")


def mostrar_inventario():
    # Muestra todos los productos del inventario.|

    print("\n===== INVENTARIO =====")

    for producto in inventario:
        print(
            f"Producto: {producto[0]} | "
            f"Cantidad: {producto[1]} | "
            f"Precio: ${producto[2]}"
        )


# ==============================
# Pruebas del reto
# ==============================

actualizar_precio("Mouse", 60)

registrar_venta("Laptop", 2)

registrar_venta("Teclado", 15)

añadir_producto("Monitor", 8, 900)

añadir_producto("Mouse", 10, 60)

mostrar_inventario()