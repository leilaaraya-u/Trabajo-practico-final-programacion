from models.producto import Producto
from models.cliente import Cliente
from models.detalle_venta import DetalleVenta
from models.venta import Venta
from models.movimiento_stock import MovimientoStock
from utils.ordenamiento import quicksort_productos


class KioscoService:
    def __init__(self):
        self.productos = []
        self.clientes = []
        self.ventas = []
        self.movimientos_stock = []

        self._seq_producto = 1
        self._seq_cliente = 1
        self._seq_venta = 1
        self._seq_movimiento = 1

    # --- CU9: Gestionar productos ---
    def registrar_producto(self, nombre: str, categoria: str, precio: float, stock: int):
        producto = Producto(self._seq_producto, nombre, categoria, precio, stock)
        self.productos.append(producto)
        self._seq_producto += 1
        return producto

    def listar_productos_ordenados(self, criterio: str = "precio", descendente: bool = False):
        return quicksort_productos(self.productos, criterio=criterio, descendente=descendente)

    def buscar_producto_por_id(self, id_producto: int):
        return next((p for p in self.productos if p.id_producto == id_producto), None)

    # --- CU11: Gestionar clientes ---
    def registrar_cliente(self, nombre: str, dni: str, telefono: str = ""):
        cliente = Cliente(self._seq_cliente, nombre, dni, telefono)
        self.clientes.append(cliente)
        self._seq_cliente += 1
        return cliente

    def buscar_cliente_por_id(self, id_cliente: int):
        return next((c for c in self.clientes if c.id_cliente == id_cliente), None)

    # --- CU16: Actualizar stock/inventario ---
    def actualizar_stock_producto(self, id_producto: int, tipo: str, cantidad: int, motivo: str):
        producto = self.buscar_producto_por_id(id_producto)
        if producto is None:
            raise ValueError(f"No existe producto con ID {id_producto}.")

        variacion = cantidad if tipo == "INGRESO" else -cantidad
        producto.actualizar_stock(variacion)

        movimiento = MovimientoStock(self._seq_movimiento, producto, tipo, cantidad, motivo)
        self.movimientos_stock.append(movimiento)
        self._seq_movimiento += 1
        return movimiento

    # --- CU2: Registrar venta ---
    def registrar_venta(self, id_cliente: int, items: list):
        """
        Registra una venta completa.
        'items' es una lista de tuplas: [(id_producto, cantidad), ...]
        """
        cliente = self.buscar_cliente_por_id(id_cliente)
        if cliente is None:
            raise ValueError(f"No existe cliente con ID {id_cliente}.")
        if not items:
            raise ValueError("La venta debe tener al menos un producto.")

        venta = Venta(self._seq_venta, cliente)

        detalles_validados = []
        for id_prod, cant in items:
            producto = self.buscar_producto_por_id(id_prod)
            if producto is None:
                raise ValueError(f"No existe producto con ID {id_prod}.")
            detalle = DetalleVenta(producto, cant)
            detalles_validados.append((producto, detalle))

        for producto, detalle in detalles_validados:
            venta.agregar_detalle(detalle)
            self.actualizar_stock_producto(
                id_producto=producto.id_producto,
                tipo="EGRESO",
                cantidad=detalle.cantidad,
                motivo=f"Venta #{self._seq_venta}",
            )

        self.ventas.append(venta)
        self._seq_venta += 1
        return venta