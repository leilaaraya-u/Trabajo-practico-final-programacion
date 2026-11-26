def quicksort_productos(productos: list, criterio: str = "precio", descendente: bool = False) -> list:
    """
    Ordena una lista de objetos Producto utilizando el algoritmo Quicksort.
    Criterios válidos: 'precio', 'stock', 'nombre'.
    """
    if len(productos) <= 1:
        return productos

    obtener_valor = {
        "precio": lambda p: p.precio,
        "stock": lambda p: p.stock,
        "nombre": lambda p: p.nombre.lower(),
    }.get(criterio)

    if obtener_valor is None:
        raise ValueError("Criterio de ordenamiento no válido. Use 'precio', 'stock' o 'nombre'.")

    pivote = productos[len(productos) // 2]
    valor_pivote = obtener_valor(pivote)

    menores = [p for p in productos if obtener_valor(p) < valor_pivote]
    iguales = [p for p in productos if obtener_valor(p) == valor_pivote]
    mayores = [p for p in productos if obtener_valor(p) > valor_pivote]

    if descendente:
        return (
            quicksort_productos(mayores, criterio, descendente)
            + iguales
            + quicksort_productos(menores, criterio, descendente)
        )

    return (
        quicksort_productos(menores, criterio, descendente)
        + iguales
        + quicksort_productos(mayores, criterio, descendente)
    )