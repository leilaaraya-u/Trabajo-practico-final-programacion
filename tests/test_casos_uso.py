import pytest
from services.kiosco_service import KioscoService


@pytest.fixture
def service():
    return KioscoService()


def test_cu9_gestionar_productos_y_ordenar_quicksort(service):
    service.registrar_producto("Yerba Playadito 500g", "Almacén", 3200.0, 8)
    service.registrar_producto("Caramelos Sugus", "Golosinas", 500.0, 40)
    service.registrar_producto("Gaseosa 2.25L", "Bebidas", 2800.0, 12)

    ordenados = service.listar_productos_ordenados(criterio="precio")
    precios = [p.precio for p in ordenados]
    assert precios == [500.0, 2800.0, 3200.0]


def test_cu11_gestionar_clientes(service):
    cli = service.registrar_cliente("Lucía Fernández", "38999888", "3514445566")
    encontrado = service.buscar_cliente_por_id(cli.id_cliente)
    assert encontrado is not None
    assert encontrado.nombre == "Lucía Fernández"


def test_cu16_actualizar_stock_inventario(service):
    prod = service.registrar_producto("Galletitas Oreo", "Galletitas", 1400.0, 10)
    mov = service.actualizar_stock_producto(prod.id_producto, "INGRESO", 15, "Compra mayorista")
    assert prod.stock == 25
    assert mov.tipo == "INGRESO"
    assert len(service.movimientos_stock) == 1


def test_cu2_registrar_venta(service):
    cli = service.registrar_cliente("Carlos Ruiz", "30111222")
    p1 = service.registrar_producto("Turrón Arcor", "Golosinas", 400.0, 30)
    p2 = service.registrar_producto("Jugo Baggio", "Bebidas", 700.0, 15)

    venta = service.registrar_venta(cli.id_cliente, [(p1.id_producto, 3), (p2.id_producto, 2)])

    assert venta.calcular_total() == 2600.0
    assert p1.stock == 27
    assert p2.stock == 13
    assert len(service.movimientos_stock) == 2