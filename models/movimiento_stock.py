from models.producto import Producto


class MovimientoStock:
    def __init__(self, id_movimiento: int, producto: Producto, tipo: str, cantidad: int, motivo: str, fecha: str = "26/11/2026"):
        if tipo not in ("INGRESO", "EGRESO"):
            raise ValueError("El tipo de movimiento debe ser 'INGRESO' o 'EGRESO'.")
        if cantidad <= 0:
            raise ValueError("La cantidad del movimiento debe ser mayor a cero.")

        self.id_movimiento = id_movimiento
        self.producto = producto
        self.tipo = tipo
        self.cantidad = cantidad
        self.motivo = motivo
        self.fecha = fecha

    def __str__(self):
        signo = "+" if self.tipo == "INGRESO" else "-"
        return f"[{self.fecha}] {self.tipo} | {self.producto.nombre}: {signo}{self.cantidad} u. ({self.motivo})"