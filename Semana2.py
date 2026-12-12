
class Producto:
    # Constructor de la clase
    def __init__(self, nombre, precio, marca, stock):
        self.nombre = nombre
        self.precio = precio
        self.marca = marca
        self.stock = stock

    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Precio: $", self.precio)
        print("Marca:", self.marca)
        print("Stock disponible:", self.stock)
        print("--------------------------")

    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            print("Venta realizada correctamente.")
        else:
            print("No hay suficiente stock.")

    def agregar_stock(self, cantidad):
        self.stock += cantidad
        print("Stock actualizado correctamente.")

producto1 = Producto("Audífonos Bluetooth", 15.00, "JBL", 10)
producto2 = Producto("Smartwatch", 25.00, "Xiaomi", 8)


print("INVENTARIO DE PRODUCTOS TECNOLÓGICOS")
producto1.mostrar_informacion()
producto2.mostrar_informacion()

producto1.vender(2)

producto2.agregar_stock(5)

print("\nINVENTARIO ACTUALIZADO")
producto1.mostrar_informacion()
producto2.mostrar_informacion()