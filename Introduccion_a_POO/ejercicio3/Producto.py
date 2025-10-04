class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            print(f"Se vendieron {cantidad} unidades de {self.nombre}. Stock restante: {self.stock}")
        else:
            print("Stock insuficiente")

    def reabastecer(self, cantidad):
        self.stock += cantidad
        print(f"Se reabasteció {cantidad} unidades. Stock actual: {self.stock}")
producto1 = Producto("Laptop", 1000.0, 10)
producto1.vender(3)
producto1.reabastecer(5)
