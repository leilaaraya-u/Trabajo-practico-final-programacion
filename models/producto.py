class Producto:
    def __init__(self, id_producto: int, nombre: str, categoria: str, precio: float, stock: int):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        if stock < 0:
            raise ValueError("El stock inicial no puede ser negativo.")

        self.id_producto = id_producto
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.stock = stock

    def actualizar_stock(self, cantidad: int):
        """Suma o resta unidades al stock actual validando que no quede negativo."""
        nuevo_stock = self.stock + cantidad
        if nuevo_stock < 0:
            raise ValueError(f"Stock insuficiente para '{self.nombre}'. Disponible: {self.stock}")
        self.stock = nuevo_stock

    def __str__(self):
        return f"[{self.id_producto}] {self.nombre} ({self.categoria}) - ${self.precio:.2f} | Stock: {self.stock}"