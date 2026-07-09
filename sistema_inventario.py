class Producto:
    def __init__(self, nombre, precio, cantidad):
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")

        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")

        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")

        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def actualizar_precio(self, nuevo_precio):
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.precio = nuevo_precio

    def actualizar_cantidad(self, nueva_cantidad):
        if nueva_cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        self.cantidad = nueva_cantidad

    def calcular_valor_total(self):
        return self.precio * self.cantidad

    def __str__(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f} | Cantidad: {self.cantidad}"


class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def buscar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre.lower() == nombre.lower():
                return producto

        return None

    def calcular_valor_inventario(self):
        total = 0

        for producto in self.productos:
            total += producto.calcular_valor_total()

        return total

    def listar_productos(self):
        if not self.productos:
            print("El inventario está vacío.")
            return

        print("\n--- Inventario ---")

        for producto in self.productos:
            print(producto)


def menu_principal(inventario):
    while True:
        print("\n===== SISTEMA DE INVENTARIO =====")
        print("1. Agregar producto")
        print("2. Buscar producto")
        print("3. Listar productos")
        print("4. Calcular valor total del inventario")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            try:
                nombre = input("Nombre del producto: ")
                precio = float(input("Precio: "))
                cantidad = int(input("Cantidad: "))

                producto = Producto(nombre, precio, cantidad)
                inventario.agregar_producto(producto)

                print("Producto agregado correctamente.")

            except ValueError as e:
                print(f"Error: {e}")

        elif opcion == "2":
            nombre = input("Ingrese el nombre del producto: ")

            producto = inventario.buscar_producto(nombre)

            if producto:
                print(producto)
            else:
                print("Producto no encontrado.")

        elif opcion == "3":
            inventario.listar_productos()

        elif opcion == "4":
            total = inventario.calcular_valor_inventario()
            print(f"Valor total del inventario: ${total:.2f}")

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    inventario = Inventario()
    menu_principal(inventario)
