class Persona:
    def __init__(self, nombre, paterno, materno, edad, ci):
        self.nombre = nombre
        self.paterno = paterno
        self.materno = materno
        self.edad = edad
        self.ci = ci

    def mostrarDatos(self):
        print(f"Nombre completo: {self.nombre} {self.paterno} {self.materno}")
        print(f"Edad: {self.edad}")
        print(f"CI: {self.ci}")

    def mayorDeEdad(self):
        return self.edad >= 18

    def modificarEdad(self, nueva_edad):
        self.edad = nueva_edad
        print(f"Edad actualizada a: {self.edad}")

persona1 = Persona("Carlos", "Gómez", "López", 20, "1234567")
persona2 = Persona("Ana", "Gómez", "Pérez", 17, "7654321")

print("Persona 1 ")
persona1.mostrarDatos()
print("Mayor de edad:", "Sí" if persona1.mayorDeEdad() else "No")

print("\n Persona 2 ")
persona2.mostrarDatos()
print("Mayor de edad:", "Sí" if persona2.mayorDeEdad() else "No")

print("\nModificando edad de Persona 2 a 19:")
persona2.modificarEdad(19)
print("Mayor de edad:", "Sí" if persona2.mayorDeEdad() else "No")

print("\n¿Tienen el mismo apellido paterno?")
if persona1.paterno.lower() == persona2.paterno.lower():
    print("Sí, ambos tienen el mismo apellido paterno.")
else:
    print("No, tienen apellidos paternos diferentes.")
