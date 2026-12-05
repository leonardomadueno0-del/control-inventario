from datetime import datetime


class Producto:
    def __init__(self, clave, nombre, cantidad, costo, precio):
        self.clave = clave
        self.nombre = nombre
        self.cantidad = cantidad
        self.costo = costo
        self.precio = precio


def calcular_utilidad(producto, unidades):
    return (producto.precio - producto.costo) * unidades


def ingresar_producto(inventario):
    while True:
        clave = input("Ingrese la clave del producto: ").strip()
        if clave == "":
            print("La clave no puede estar vacia.")
            continue
        existe = False
        for p in inventario:
            if p.clave == clave:
                existe = True
        if existe:
            print("Esa clave ya existe, intenta con otra.")
        else:
            break

    nombre = input("Ingrese el nombre del producto: ").strip()

    while True:
        try:
            cantidad = int(input("Ingrese la cantidad: "))
            if cantidad < 0:
                print("La cantidad no puede ser negativa.")
                continue
            break
        except ValueError:
            print("Debes escribir un numero entero.")

    while True:
        try:
            costo = float(input("Ingrese el costo: "))
            if costo < 0:
                print("El costo no puede ser negativo.")
                continue
            break
        except ValueError:
            print("Debes escribir un numero.")

    while True:
        try:
            precio = float(input("Ingrese el precio de venta: "))
            if precio < 0:
                print("El precio no puede ser negativo.")
                continue
            break
        except ValueError:
            print("Debes escribir un numero.")

    nuevo = Producto(clave, nombre, cantidad, costo, precio)
    inventario.append(nuevo)
    print("Producto agregado correctamente.")
    return nuevo


def quitar_producto(inventario):
    clave = input("Ingrese la clave del producto que desee eliminar: ").strip()
    encontrado = None
    for p in inventario:
        if p.clave == clave:
            encontrado = p
            break

    if encontrado is None:
        print("No se encontro un producto con esa clave.")
        return False

    confirmar = input(f"Seguro que quieres eliminar {encontrado.nombre}? s/n: ").strip().lower()
    if confirmar == "s":
        inventario.remove(encontrado)
        print("Producto eliminado correctamente.")
        return True
    else:
        print("Eliminacion cancelada.")
        return False


def modificar_producto(inventario):
    clave = input("Ingrese la clave del producto a modificar: ").strip()
    encontrado = None
    for p in inventario:
        if p.clave == clave:
            encontrado = p
            break

    if encontrado is None:
        print("No se encontro un producto con esa clave.")
        return False

    print(f"Clave: {encontrado.clave} | Nombre: {encontrado.nombre} | Cantidad: {encontrado.cantidad} | Costo: {encontrado.costo} | Precio: {encontrado.precio}")

    nuevo_nombre = input("Nuevo nombre (Enter para dejarlo igual): ").strip()
    if nuevo_nombre != "":
        encontrado.nombre = nuevo_nombre

    texto_cantidad = input("Nueva cantidad (Enter para dejarla igual): ").strip()
    if texto_cantidad != "":
        try:
            nueva_cantidad = int(texto_cantidad)
            if nueva_cantidad < 0:
                print("La cantidad no puede ser negativa, se conserva la anterior.")
            else:
                encontrado.cantidad = nueva_cantidad
        except ValueError:
            print("Debes escribir un numero entero, se conserva la anterior.")

    texto_costo = input("Nuevo costo (Enter para dejarlo igual): ").strip()
    if texto_costo != "":
        try:
            nuevo_costo = float(texto_costo)
            if nuevo_costo < 0:
                print("El costo no puede ser negativo, se conserva el anterior.")
            else:
                encontrado.costo = nuevo_costo
        except ValueError:
            print("Debes escribir un numero, se conserva el anterior.")

    texto_precio = input("Nuevo precio de venta (Enter para dejarlo igual): ").strip()
    if texto_precio != "":
        try:
            nuevo_precio = float(texto_precio)
            if nuevo_precio < 0:
                print("El precio no puede ser negativo, se conserva el anterior.")
            else:
                encontrado.precio = nuevo_precio
        except ValueError:
            print("Debes escribir un numero, se conserva el anterior.")

    print("Producto modificado correctamente.")
    return True


def clasificar_existencia(cantidad):
    if cantidad == 0:
        return "Agotado"
    elif cantidad < 5:
        return "Bajo stock"
    else:
        return "Suficiente"


def imprimir_inventario(inventario):
    if len(inventario) == 0:
        print("No hay productos en el inventario.")
        return
    for p in inventario:
        estado = clasificar_existencia(p.cantidad)
        print(f"Clave: {p.clave} | Nombre: {p.nombre} | Cantidad: {p.cantidad} | Estado: {estado}")


def generar_reporte(inventario):
    if len(inventario) == 0:
        print("No hay productos en el inventario.")
        return

    print(f"\nFecha del reporte: {datetime.now().strftime('%d/%m/%Y %H:%M')}")

    print("\n=== INVENTARIO ACTUAL ===")
    for p in inventario:
        print(f"Clave: {p.clave} | Nombre: {p.nombre} | Cantidad: {p.cantidad}")

    total_unidades_vendidas = 0
    total_ganado = 0.0
    total_utilidad = 0.0

    print("\n=== REGISTRO DE VENTAS ===")
    for p in inventario:
        while True:
            texto_vendidas = input(f"Unidades vendidas de {p.nombre} (Enter si no vendiste): ").strip()
            if texto_vendidas == "":
                unidades_vendidas = 0
                break
            try:
                unidades_vendidas = int(texto_vendidas)
                if unidades_vendidas < 0:
                    print("Las unidades no pueden ser negativas.")
                    continue
                if unidades_vendidas > p.cantidad:
                    print(f"Solo hay {p.cantidad} unidades en existencia.")
                    continue
                break
            except ValueError:
                print("Debes escribir un numero entero.")

        p.cantidad = p.cantidad - unidades_vendidas
        total_unidades_vendidas += unidades_vendidas
        total_ganado += p.precio * unidades_vendidas
        total_utilidad += calcular_utilidad(p, unidades_vendidas)

    print("\n=== INVENTARIO NUEVO ===")
    for p in inventario:
        print(f"Clave: {p.clave} | Nombre: {p.nombre} | Cantidad: {p.cantidad}")

    print("\n=== RESUMEN DEL REPORTE ===")
    print(f"Total de unidades vendidas: {total_unidades_vendidas}")
    print(f"Total ganado (ingreso): ${total_ganado:.2f}")
    print(f"Total de utilidades: ${total_utilidad:.2f}")

