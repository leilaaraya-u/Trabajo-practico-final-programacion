import pytest
from models.producto import Producto
from models.cliente import Cliente
from models.detalle_venta import DetalleVenta
from models.venta import Venta
from models.movimiento_stock import MovimientoStock


def test_clase_producto_actualiza_stock():
    prod = Producto(1, "Alfajor Jorgito", "Golosinas", 850.0, 20)
    prod.actualizar_stock(-5)
    assert prod.stock == 15

    with pytest.raises(ValueError):
        prod.actualizar_stock(-30)


def test_clase_cliente_creacion():
    cli = Cliente(1, "Juan Pérez", "35123456", "3515551234")
    assert cli.nombre == "Juan Pérez"
    assert cli.dni == "35123456"


def test_clase_detalle_venta_calcula_subtotal():
    prod = Producto(1, "Coca-Cola 500ml", "Bebidas", 1500.0, 10)
    detalle = DetalleVenta(prod, 3)
    assert detalle.calcular_subtotal() == 4500.0


def test_clase_venta_calcula_total():
    cli = Cliente(1, "Ana Gómez", "40111222")
    p1 = Producto(1, "Papas Lays", "Snacks", 1200.0, 10)
    p2 = Producto(2, "Agua Mineral", "Bebidas", 900.0, 10)
    venta = Venta(1, cli)
    venta.agregar_detalle(DetalleVenta(p1, 2))  # 2400
    venta.agregar_detalle(DetalleVenta(p2, 1))  # 900
    assert venta.calcular_total() == 3300.0


def test_clase_movimiento_stock_creacion():
    prod = Producto(1, "Chicles Beldent", "Golosinas", 600.0, 50)
    mov = MovimientoStock(1, prod, "INGRESO", 10, "Reposición proveedor")
    assert mov.tipo == "INGRESO"
    assert mov.cantidad == 10