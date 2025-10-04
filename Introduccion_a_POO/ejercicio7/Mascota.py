class Mascota:
    def __init__(self, nombre, tipo, energia):
        self.nombre = nombre
        self.tipo = tipo
        self.energia = energia

    def alimentar(self):
        self.energia += 20
        if self.energia > 100:
            self.energia = 100
        print(f"{self.nombre} fue alimentado. Energía actual: {self.energia}")

    def jugar(self):
        self.energia -= 15
        if self.energia < 0:
            self.energia = 0
        print(f"{self.nombre} jugó. Energía actual: {self.energia}")

    def mostrarEnergia(self):
        print(f"{self.nombre} ({self.tipo}) tiene {self.energia} de energía.")

mascota1 = Mascota("Firulais", "Perro", 50)
mascota2 = Mascota("Michi", "Gato", 80)

print(" Mascota 1:")
mascota1.mostrarEnergia()
mascota1.alimentar()
mascota1.jugar()
mascota1.mostrarEnergia()

print("\n Mascota 2:")
mascota2.mostrarEnergia()
mascota2.alimentar()
mascota2.jugar()
mascota2.mostrarEnergia()
