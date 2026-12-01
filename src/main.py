
# Sistema de gestión de Mueblería Morales
# Autor: Zaid Carbajal Morales

productos = {}
ventas = []

def registrar_producto():
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad disponible: "))

    productos[nombre] = {
        "precio": precio,
        "cantidad": cantidad
    }

    print("Producto registrado correctamente.")

def consultar_inventario():
    print("\n--- INVENTARIO ---")

    for nombre, datos in productos.items():
        print(f"{nombre} | Precio: ${datos['precio']} | Existencias: {datos['cantidad']}")

def registrar_venta():
    nombre = input("Producto vendido: ")

    if nombre not in productos:
        print("Producto no encontrado.")
        return

    cantidad = int(input("Cantidad vendida: "))

    if cantidad <= 0:
        print("Cantidad inválida.")
        return

    if cantidad > productos[nombre]["cantidad"]:
        print("Inventario insuficiente.")
        return

    total = productos[nombre]["precio"] * cantidad
    productos[nombre]["cantidad"] -= cantidad

    ventas.append({
        "producto": nombre,
        "cantidad": cantidad,
        "total": total
    })

    print(f"Venta registrada. Total: ${total:.2f}")

def reporte_ventas():
    print("\n--- REPORTE DE VENTAS ---")

    total = 0

    for venta in ventas:
        print(venta)
        total += venta["total"]

    print(f"Total de ventas: ${total:.2f}")

def menu():
    while True:
        print("\n=== MUEBLERÍA MORALES ===")
        print("1. Registrar producto")
        print("2. Consultar inventario")
        print("3. Registrar venta")
        print("4. Reporte de ventas")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")

        try:
            if opcion == "1":
                registrar_producto()
            elif opcion == "2":
                consultar_inventario()
            elif opcion == "3":
                registrar_venta()
            elif opcion == "4":
                reporte_ventas()
            elif opcion == "5":
                print("Hasta pronto.")
                break
            else:
                print("Opción inválida.")
        except ValueError:
            print("Introduce un valor numérico válido.")

if __name__ == "__main__":
    menu()
