class Carta:
    def __init__(self, codigo, descripcion):
        self.codigo = codigo
        self.descripcion = descripcion

    def __str__(self):
        return f"Carta {self.codigo}: {self.descripcion[:30]}..."


class Buzon:
    def __init__(self, numero):
        self.numero = numero
        self.cartas = []

    def agregar_carta(self, carta):
        self.cartas.append(carta)

    def eliminar_carta_por_codigo(self, codigo):
        self.cartas = [c for c in self.cartas if c.codigo != codigo]

    def buscar_cartas_por_destinatario(self, destinatario, remitentes):
        return [c for c in self.cartas if remitentes[c.codigo][1] == destinatario]

    def buscar_por_remitente(self, remitente, remitentes):
        return [(c, remitentes[c.codigo][1]) for c in self.cartas if remitentes[c.codigo][0] == remitente]

    def buscar_palabra_clave(self, palabra, remitentes):
        resultados = []
        for c in self.cartas:
            if palabra.lower() in c.descripcion.lower():
                codigo = c.codigo
                remitente, destinatario = remitentes[codigo]
                resultados.append((codigo, remitente, destinatario))
        return resultados


# Remitente y destinatario por código
remitentes = {
    "C123": ("Juan Álvarez", "Peter Chaves"),
    "C456": ("Pepe Mujica", "Wilmer Pérez"),
    "C789": ("Paty Vasques", "Pepe Mujica")
}

# Instanciación de cartas
carta1 = Carta("C123", "Querido amigo, esta carta es importante porque habla del amor y de la esperanza.")
carta2 = Carta("C456", "Te escribo para decirte que no te ama, por lo tanto... continúa la carta.")
carta3 = Carta("C789", "Esta carta contiene la palabra AMOR y también amistad.")

# Crear buzones con cartas
buzon1 = Buzon("001")
buzon1.agregar_carta(carta1)
buzon1.agregar_carta(carta2)
buzon1.agregar_carta(carta3)

buzon2 = Buzon("002")
buzon2.agregar_carta(carta2)
buzon2.agregar_carta(carta3)
buzon2.agregar_carta(carta1)

buzon3 = Buzon("003")
buzon3.agregar_carta(carta3)
buzon3.agregar_carta(carta1)
buzon3.agregar_carta(carta2)

buzones = [buzon1, buzon2, buzon3]

# --- c) Cuántas cartas recibió el destinatario "Pepe Mujica"
contador_pepe = 0
for b in buzones:
    cartas = b.buscar_cartas_por_destinatario("Pepe Mujica", remitentes)
    contador_pepe += len(cartas)
print(f"\nPepe Mujica recibió {contador_pepe} cartas.")

# --- d) Eliminar carta cuyo código sea "C456"
for b in buzones:
    b.eliminar_carta_por_codigo("C456")
print("\nCartas con código 'C456' eliminadas de todos los buzones.")

# --- e) Verificar si "Pepe Mujica" ha enviado alguna carta
print("\nCartas enviadas por 'Pepe Mujica':")
for b in buzones:
    resultados = b.buscar_por_remitente("Pepe Mujica", remitentes)
    for carta, destinatario in resultados:
        print(f"- {carta.codigo} → {destinatario}")

# --- f y g) Buscar palabra clave "amor" en descripciones y mostrar coincidencias
palabra_clave = "amor"
print(f"\nCartas que contienen la palabra clave '{palabra_clave}':")
for b in buzones:
    coincidencias = b.buscar_palabra_clave(palabra_clave, remitentes)
    for codigo, remitente, destinatario in coincidencias:
        print(f"- Código: {codigo}, Remitente: {remitente}, Destinatario: {destinatario}")
