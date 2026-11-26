from models.producto import Producto


class DetalleVenta:
    def __init__(self, producto: Producto, cantidad: int):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a cero.")
        if cantidad > producto.stock:
            raise ValueError(f"Stock insuficiente para '{producto.nombre}'. Disponible: {producto.stock}")

        self.producto = producto
        self.cantidad = cantidad
        self.precio_unitario = producto.precio

    def calcular_subtotal(self) -> float:
        return self.precio_unitario * self.cantidad

    def __str__(self):
        return f"  - {self.producto.nombre} x{self.cantidad} (${self.precio_unitario:.2f} c/u) = ${self.calcular_subtotal():.2f}"