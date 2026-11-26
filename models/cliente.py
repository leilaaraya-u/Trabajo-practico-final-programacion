class Cliente:
    def __init__(self, id_cliente: int, nombre: str, dni: str, telefono: str = ""):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.dni = dni
        self.telefono = telefono

    def __str__(self):
        return f"[{self.id_cliente}] {self.nombre} (DNI: {self.dni})"