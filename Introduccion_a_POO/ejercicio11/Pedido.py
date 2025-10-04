class Empleado:
    def __init__(self, nombre, rol):
        self._nombre = nombre
        self._rol = rol

    def __del__(self):
        print(f"Empleado {self._nombre} ha sido eliminado.")

    # Getters
    def get_nombre(self):
        return self._nombre

    def get_rol(self):
        return self._rol

    # Setters
    def set_nombre(self, nombre):
        self._nombre = nombre

    def set_rol(self, rol):
        self._rol = rol

    def mostrar_info(self):
        print(f"Empleado: {self._nombre}, Rol: {self._rol}")


class Pedido:
    def __init__(self, productos, estado):
        self._productos = productos  # lista de strings
        self._estado = estado

    def __del__(self):
        print("Pedido eliminado del sistema.")

    # Getters
    def get_productos(self):
        return self._productos

    def get_estado(self):
        return self._estado

    # Setters
    def set_productos(self, productos):
        self._productos = productos

    def set_estado(self, estado):
        self._estado = estado

    def mostrar_info(self):
        print(f"Pedido: {', '.join(self._productos)} | Estado: {self._estado}")

empleado1 = Empleado("Lucía", "Tomadora de pedidos")
empleado1.mostrar_info()

pedido1 = Pedido(["Café Latte", "Croissant"], "registrado")
pedido1.mostrar_info()
