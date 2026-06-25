def cargar_productos_iniciales():
    """
    Carga la disposición inicial de productos en la góndola,
    según la ubicación dada por el enunciado.
    """

    productos = []

    productos.append({"nombre": "botellas", "cantidad": 10, "fila": 1, "columna": 2})
    productos.append({"nombre": "frascos", "cantidad": 8, "fila": 1, "columna": 4})
    productos.append({"nombre": "fideos", "cantidad": 15, "fila": 2, "columna": 3})
    productos.append({"nombre": "leche", "cantidad": 12, "fila": 3, "columna": 4})

    return productos


def alta_producto(productos):
    """
    Pide los datos de un producto nuevo y lo agrega a la lista.

    Parámetro: productos (lista de diccionarios).

    No devuelve nada, agrega el producto directamente a la lista.
    """

    nombre = input("Ingrese el nombre del producto: ")
    cantidad = int(input("Ingrese la cantidad: "))
    fila = int(input("Ingrese la fila: "))
    columna = int(input("Ingrese la columna: "))

    nuevo_producto = {"nombre": nombre, "cantidad": cantidad, "fila": fila, "columna": columna}

    productos.append(nuevo_producto)

    print("Producto agregado correctamente")

    return None


def baja_producto(productos, hubo_alta):
    """
    Pide el nombre de un producto y, si existe, lo elimina de la lista.
    Solo funciona si ya se realizó al menos un alta de producto.

    Parámetros: productos (lista de diccionarios), hubo_alta (booleano).

    No devuelve nada, elimina el producto directamente de la lista.
    """

    if hubo_alta == False:

        print("No se puede dar baja porque todavía no se realizó ningun alta")

    else:

        nombre_buscar = input("Ingrese el nombre del producto a eliminar: ")

        encontrado = False

        producto_a_eliminar = None

        for producto in productos:

            if encontrado == False and producto["nombre"].lower() == nombre_buscar.lower():

                encontrado = True

                producto_a_eliminar = producto

        if encontrado == True:

            productos.remove(producto_a_eliminar)

            print("Producto eliminado correctamente")

        else:

            print("No se encontró el producto")

    return None


def modificar_producto(productos, hubo_alta):
    """
    Pide el nombre de un producto y, si existe, permite modificar
    su cantidad o su ubicación (fila y columna).
    Solo funciona si ya se realizó al menos un alta de producto.

    Parámetros: productos (lista de diccionarios), hubo_alta (booleano).

    No devuelve nada, modifica directamente el diccionario encontrado.
    """

    if hubo_alta == False:

        print("No se puede modificar porque todavía no se realizo ningun alta")

    else:

        nombre_buscar = input("Ingrese el nombre del producto a modificar: ")

        encontrado = False

        for producto in productos:

            if encontrado == False and producto["nombre"].lower() == nombre_buscar.lower():

                encontrado = True

                print("Producto encontrado:", producto)

                dato = input("¿Qué desea modificar? (cantidad/ubicacion): ")

                if dato == "cantidad":

                    nueva_cantidad = int(input("Ingrese la nueva cantidad: "))
                    producto["cantidad"] = nueva_cantidad

                    print("Cantidad modificada correctamente")

                elif dato == "ubicacion":

                    nueva_fila = int(input("Ingrese la nueva fila: "))
                    nueva_columna = int(input("Ingrese la nueva columna: "))

                    producto["fila"] = nueva_fila
                    producto["columna"] = nueva_columna

                    print("Ubicación modificada correctamente")

                else:

                    print("Opcion invalida")

        if encontrado == False:

            print("No se encontro el producto")

    return None


def listar_productos(productos):
    """
    Muestra por pantalla todos los productos con sus datos.

    Parámetro: productos (lista de diccionarios).

    No devuelve nada, solo imprime los resultados en pantalla.
    """

    for producto in productos:

        print("----------------------")
        print("Nombre:", producto["nombre"])
        print("Cantidad:", producto["cantidad"])
        print("Ubicación: fila", producto["fila"], "- columna", producto["columna"])

    return None


def listar_ordenado_por_nombre(productos):
    """
    Ordena una COPIA de la lista de productos por nombre de manera
    ascendente, usando el método de la burbuja, y la muestra por pantalla.

    Parámetro: productos (lista de diccionarios).

    No devuelve nada, solo imprime la lista ya ordenada. La lista
    original no se modifica, porque trabajamos sobre una copia.
    """

    copia_productos = productos.copy()

    for i in range(len(copia_productos) - 1):

        for j in range(len(copia_productos) - 1 - i):

            if copia_productos[j]["nombre"] > copia_productos[j + 1]["nombre"]:

                aux = copia_productos[j]
                copia_productos[j] = copia_productos[j + 1]
                copia_productos[j + 1] = aux

    for producto in copia_productos:

        print("----------------------")
        print("Nombre:", producto["nombre"])
        print("Cantidad:", producto["cantidad"])
        print("Ubicación: fila", producto["fila"], "- columna", producto["columna"])

    return None