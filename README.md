# Sistema de Gestión de Kiosco — Trabajo Final Programación II

Aplicación desarrollada en **Python** aplicando Programación Orientada a Objetos (POO), algoritmos de ordenamiento recursivo y pruebas unitarias, tomando como base el análisis y diseño de la materia **Modelado de Sistemas** (Tecnicatura Superior en Desarrollo de Software - ITSC).

## Características Implementadas
- **5 Clases del Dominio (`models/`):** `Producto`, `Cliente`, `DetalleVenta`, `Venta` y `MovimientoStock`.
- **4 Casos de Uso (`services/kiosco_service.py`):**
  - **CU9:** Gestionar productos (alta y listado ordenado).
  - **CU11:** Gestionar clientes (alta y consulta).
  - **CU2:** Registrar venta (cálculo automático de subtotales, totales y validación de stock).
  - **CU16:** Actualizar stock/inventario (registro de ingresos y egresos).
- **Algoritmo de Ordenamiento (`utils/ordenamiento.py`):** Implementación manual de **Quicksort** para ordenar productos por precio, stock o nombre.
- **9 Pruebas Unitarias (`tests/`):** 5 tests de modelos (uno por clase) y 4 tests de casos de uso (uno por cada CU) usando `pytest`.

## Cómo ejecutar el proyecto

1. Clonar el repositorio e ingresar a la carpeta:
   ```bash
   git clone <URL_DE_TU_REPOSITORIO>
   cd kiosco_final