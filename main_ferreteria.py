from funciones_ferreteria import (
    cargar_estanteria,
    reponer_mercaderia,
    vender_mercaderia,
    listar_inventario
)

estanteria = cargar_estanteria()

def menu():
    print("""
    ========= FERRETERÍA =========
    1. Reponer mercadería
    2. Vender mercadería
    3. Listar inventario
    5. Salir
    ===============================
    """)

while True:
    menu()
    opcion = int(input("Ingrese opción: "))

    if opcion == 1:
        reponer_mercaderia(estanteria)
    elif opcion == 2:
        vender_mercaderia(estanteria)
    elif opcion == 3:
        listar_inventario(estanteria)
    elif opcion == 5:
        print("Programa finalizado")
        break
    else:
        print("Opción incorrecta")