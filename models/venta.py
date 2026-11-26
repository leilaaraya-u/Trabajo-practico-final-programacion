from models.cliente import Cliente
from models.detalle_venta import DetalleVenta


class Venta:
    def __init__(self, id_venta: int, cliente: Cliente, fecha: str = "26/11/2026"):
        self.id_venta = id_venta
        self.cliente = cliente
        self.fecha = fecha
        self.detalles = []

    def agregar_detalle(self, detalle: DetalleVenta):
        self.detalles.append(detalle)

    def calcular_total(self) -> float:
        return sum(detalle.calcular_subtotal() for detalle in self.detalles)

    def __str__(self):
        lineas = [f"Venta #{self.id_venta} | Fecha: {self.fecha} | Cliente: {self.cliente.nombre}"]
        for d in self.detalles:
            lineas.append(str(d))
        lineas.append(f"TOTAL: ${self.calcular_total():.2f}")
        return "\n".join(lineas)