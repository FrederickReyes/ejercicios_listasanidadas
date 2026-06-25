from funciones_almacen import (
    cargar_productos_iniciales,
    alta_producto,
    baja_producto,
    modificar_producto,
    listar_productos,
    listar_ordenado_por_nombre
)

productos = cargar_productos_iniciales()

hubo_alta = False

def menu():
    print("""
    ========= ALMACEN DE BARRIO =========
    1. Alta de productos
    2. Baja de productos
    3. Modificar productos
    4. Listar productos
    5. Listar productos ordenado por nombre
    6. Salir
    ======================================
    """)

while True:
    menu()
    opcion = int(input("Ingrese opcion: "))

    if opcion == 1:
        alta_producto(productos)
        hubo_alta = True
    elif opcion == 2:
        baja_producto(productos, hubo_alta)
    elif opcion == 3:
        modificar_producto(productos, hubo_alta)
    elif opcion == 4:
        listar_productos(productos)
    elif opcion == 5:
        listar_ordenado_por_nombre(productos)
    elif opcion == 6:
        print("Programa finalizado")
        break
    else:
        print("Opcion incorrecta")