class Bus:
    def __init__(self, capacidad_total):
        self.capacidad_total = capacidad_total
        self.pasajeros_actuales = 0
        self.precio_pasaje = 1.50

    def subir_pasajeros(self, cantidad):
        if self.pasajeros_actuales + cantidad <= self.capacidad_total:
            self.pasajeros_actuales += cantidad
            print(f"Subieron {cantidad} pasajeros.")
        else:
            disponibles = self.capacidad_total - self.pasajeros_actuales
            print(f"No hay suficientes asientos. Solo pueden subir {disponibles} pasajeros.")

    def cobrar_pasaje(self):
        total = self.pasajeros_actuales * self.precio_pasaje
        print(f"Se cobró un total de Bs. {total:.2f}")
        return total

    def asientos_disponibles(self):
        disponibles = self.capacidad_total - self.pasajeros_actuales
        print(f"Asientos disponibles: {disponibles}")
        return disponibles
from Bus import Bus

mi_bus = Bus(30)
mi_bus.subir_pasajeros(10)
mi_bus.subir_pasajeros(5)
mi_bus.cobrar_pasaje()
mi_bus.asientos_disponibles()
