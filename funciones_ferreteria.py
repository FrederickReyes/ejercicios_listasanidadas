def cargar_estanteria():
    """
    Carga la estantería con los cajones de tornillos y tarugos,
    según los datos del enunciado. Es una matriz de 4 filas por
    4 columnas, donde cada celda es un diccionario con el tipo,
    el milímetro y la cantidad.
    """

    estanteria = []

    fila1 = []
    fila1.append({"tipo": "tornillo", "mm": "to12", "cantidad": 65})
    fila1.append({"tipo": "tornillo", "mm": "to16", "cantidad": 86})
    fila1.append({"tipo": "tornillo", "mm": "to20", "cantidad": 65})
    fila1.append({"tipo": "tornillo", "mm": "to25", "cantidad": 45})

    fila2 = []
    fila2.append({"tipo": "tornillo", "mm": "to30", "cantidad": 68})
    fila2.append({"tipo": "tornillo", "mm": "to35", "cantidad": 73})
    fila2.append({"tipo": "tornillo", "mm": "to40", "cantidad": 85})
    fila2.append({"tipo": "tornillo", "mm": "to45", "cantidad": 89})

    fila3 = []
    fila3.append({"tipo": "tarugo", "mm": "ta4", "cantidad": 58})
    fila3.append({"tipo": "tarugo", "mm": "ta5", "cantidad": 48})
    fila3.append({"tipo": "tarugo", "mm": "ta6", "cantidad": 64})
    fila3.append({"tipo": "tarugo", "mm": "ta7", "cantidad": 96})

    fila4 = []
    fila4.append({"tipo": "tarugo", "mm": "ta8", "cantidad": 36})
    fila4.append({"tipo": "tarugo", "mm": "ta10", "cantidad": 72})
    fila4.append({"tipo": "tarugo", "mm": "ta12", "cantidad": 78})
    fila4.append({"tipo": "tarugo", "mm": "ta14", "cantidad": 71})

    estanteria.append(fila1)
    estanteria.append(fila2)
    estanteria.append(fila3)
    estanteria.append(fila4)

    return estanteria


def reponer_mercaderia(estanteria):
    """
    Pide el código de un artículo (mm) existente y la cantidad a
    reponer, y la suma al stock actual.

    Parámetro: estanteria (matriz de diccionarios, 4x4).

    No devuelve nada, modifica directamente la cantidad en la matriz.
    """

    codigo_buscar = input("Ingrese el código del artículo a reponer: ")

    encontrado = False

    for fila in estanteria:

        for cajon in fila:

            if encontrado == False and cajon["mm"].lower() == codigo_buscar.lower():

                encontrado = True

                cantidad_reponer = int(input("Ingrese la cantidad a reponer: "))

                cajon["cantidad"] = cajon["cantidad"] + cantidad_reponer

                print("Mercadería reabastecida correctamente")

    if encontrado == False:

        print("No se encontró el artículo")

    return None


def vender_mercaderia(estanteria):
    """
    Pide el código de un artículo (mm) existente y la cantidad a
    vender. Solo realiza la venta si hay stock suficiente.

    Parámetro: estanteria (matriz de diccionarios, 4x4).

    No devuelve nada, modifica directamente la cantidad en la matriz.
    """

    codigo_buscar = input("Ingrese el código del artículo a vender: ")

    encontrado = False

    for fila in estanteria:

        for cajon in fila:

            if encontrado == False and cajon["mm"].lower() == codigo_buscar.lower():

                encontrado = True

                cantidad_vender = int(input("Ingrese la cantidad a vender: "))

                if cantidad_vender > cajon["cantidad"]:

                    print("No hay stock suficiente para realizar la venta")

                else:

                    cajon["cantidad"] = cajon["cantidad"] - cantidad_vender

                    print("Venta realizada correctamente")

    if encontrado == False:

        print("No se encontró el artículo")

    return None


def listar_inventario(estanteria):
    """
    Muestra por pantalla todos los artículos de la estantería,
    organizados por fila y columna.

    Parámetro: estanteria (matriz de diccionarios, 4x4).

    No devuelve nada, solo imprime los resultados en pantalla.
    """

    for i in range(len(estanteria)):

        for j in range(len(estanteria[i])):

            cajon = estanteria[i][j]

            print("----------------------")
            print("Ubicación: fila", i + 1, "- columna", j + 1)
            print("Tipo:", cajon["tipo"])
            print("Código:", cajon["mm"])
            print("Cantidad:", cajon["cantidad"])

    return None