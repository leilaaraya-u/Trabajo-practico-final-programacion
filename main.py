from services.kiosco_service import KioscoService


def cargar_datos_iniciales(service: KioscoService):
    # Precarga de clientes (CU11)
    service.registrar_cliente("Consumidor Final", "00000000", "-")
    service.registrar_cliente("María López", "36458912", "3516123456")

    # Precarga de productos (CU9)
    service.registrar_producto("Alfajor Jorgito Chocolate", "Golosinas", 950.0, 25)
    service.registrar_producto("Coca-Cola 500ml", "Bebidas", 1600.0, 18)
    service.registrar_producto("Caramelos Sugus x10", "Golosinas", 450.0, 40)
    service.registrar_producto("Yerba Playadito 500g", "Almacén", 3400.0, 10)
    service.registrar_producto("Papas Lays Clásicas", "Snacks", 1350.0, 12)


def mostrar_menu():
    print("\n" + "=" * 45)
    print("       SISTEMA DE GESTIÓN - KIOSCO")
    print("=" * 45)
    print("1. [CU9]  Registrar nuevo producto")
    print("2. [CU9]  Listar productos ordenados (Quicksort)")
    print("3. [CU11] Registrar nuevo cliente")
    print("4. [CU11] Listar clientes")
    print("5. [CU2]  Registrar nueva venta")
    print("6. [CU2]  Ver historial de ventas")
    print("7. [CU16] Actualizar stock (Ingreso / Egreso)")
    print("8. [CU16] Ver historial de movimientos de stock")
    print("0. Salir")
    print("=" * 45)


def main():
    service = KioscoService()
    cargar_datos_iniciales(service)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        try:
            if opcion == "1":
                nombre = input("Nombre del producto: ").strip()
                categoria = input("Categoría: ").strip()
                precio = float(input("Precio ($): "))
                stock = int(input("Stock inicial: "))
                prod = service.registrar_producto(nombre, categoria, precio, stock)
                print(f"Producto registrado: {prod}")

            elif opcion == "2":
                print("\nOrdenar por: [1] Precio  [2] Stock  [3] Nombre")
                crit_op = input("Criterio (default 1): ").strip()
                criterio = {"2": "stock", "3": "nombre"}.get(crit_op, "precio")
                orden_op = input("¿Descendente? (s/N): ").strip().lower()
                descendente = orden_op == "s"

                ordenados = service.listar_productos_ordenados(criterio=criterio, descendente=descendente)
                print(f"\n--- Productos ordenados por {criterio.upper()} (Quicksort) ---")
                for p in ordenados:
                    print(p)

            elif opcion == "3":
                nombre = input("Nombre y apellido: ").strip()
                dni = input("DNI: ").strip()
                tel = input("Teléfono (opcional): ").strip()
                cli = service.registrar_cliente(nombre, dni, tel)
                print(f"Cliente registrado: {cli}")

            elif opcion == "4":
                print("\n--- Clientes Registrados ---")
                for c in service.clientes:
                    print(c)

            elif opcion == "5":
                print("\n--- Nueva Venta ---")
                for c in service.clientes:
                    print(c)
                id_cli = int(input("ID del Cliente: "))

                items = []
                while True:
                    print("\nProductos disponibles:")
                    for p in service.productos:
                        print(p)
                    id_prod = int(input("ID del Producto (0 para finalizar carga): "))
                    if id_prod == 0:
                        break
                    cant = int(input("Cantidad: "))
                    items.append((id_prod, cant))

                venta = service.registrar_venta(id_cli, items)
                print("\nVenta registrada con éxito:")
                print(venta)

            elif opcion == "6":
                print("\n--- Historial de Ventas ---")
                if not service.ventas:
                    print("Aún no hay ventas registradas.")
                for v in service.ventas:
                    print("-" * 35)
                    print(v)

            elif opcion == "7":
                for p in service.productos:
                    print(p)
                id_prod = int(input("ID del Producto: "))
                tipo = input("Tipo (INGRESO / EGRESO): ").strip().upper()
                cantidad = int(input("Cantidad: "))
                motivo = input("Motivo: ").strip()
                mov = service.actualizar_stock_producto(id_prod, tipo, cantidad, motivo)
                print(f"Stock actualizado: {mov}")

            elif opcion == "8":
                print("\n--- Movimientos de Stock ---")
                if not service.movimientos_stock:
                    print("No hay movimientos registrados.")
                for m in service.movimientos_stock:
                    print(m)

            elif opcion == "0":
                print("Saliendo del sistema. ¡Éxitos en la entrega!")
                break

            else:
                print("Opción inválida. Intente nuevamente.")

        except ValueError as e:
            print(f"\n[ERROR]: {e}")


if __name__ == "__main__":
    main()