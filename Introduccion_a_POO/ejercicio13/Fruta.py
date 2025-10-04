class Fruta:
    def __init__(self, nombre, tipo, vitaminas):
        self.nombre = nombre
        self.tipo = tipo
        self.vitaminas = vitaminas
        self.nro_vitaminas = len(vitaminas)

    def mostrarVitaminas(self):
        print(f"{self.nombre} tiene las siguientes vitaminas: {', '.join(self.vitaminas)}")

    def contarVitaminasCitricas(self):
        citricas = ["C", "A"]  # Asumimos que estas son las consideradas cítricas
        return len([v for v in self.vitaminas if v in citricas])

    def getNombre(self):
        return self.nombre

    def getVitaminas(self):
        return self.vitaminas


# Crear 3 frutas con al menos 2 vitaminas
fruta1 = Fruta("kiwi", "subtropical", ["C", "K", "E"])
fruta2 = Fruta("naranja", "cítrica", ["C", "A"])
fruta3 = Fruta("mango", "tropical", ["A", "E", "B6"])

frutas = [fruta1, fruta2, fruta3]

# b) Fruta con más vitaminas
fruta_mas_vitaminas = max(frutas, key=lambda f: f.nro_vitaminas)
print(f"\nFruta con más vitaminas: {fruta_mas_vitaminas.getNombre()} ({fruta_mas_vitaminas.nro_vitaminas})")

# c) Mostrar vitaminas de la fruta "naranja"
print("\nVitaminas de la fruta 'naranja':")
for fruta in frutas:
    if fruta.getNombre() == "naranja":
        fruta.mostrarVitaminas()

# d) Contar cuántas vitaminas cítricas hay en total
total_citricas = sum(f.contarVitaminasCitricas() for f in frutas)
print(f"\nTotal de vitaminas cítricas (A, C): {total_citricas}")

# e) Ordenar frutas alfabéticamente según el nombre de sus vitaminas
print("\nVitaminas ordenadas alfabéticamente por fruta:")
for fruta in frutas:
    vitaminas_ordenadas = sorted(fruta.getVitaminas())
    print(f"{fruta.getNombre()}: {', '.join(vitaminas_ordenadas)}")
