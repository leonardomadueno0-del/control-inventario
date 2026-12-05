import utilidades

print("\nBienvenido al Control de Inventario")
inventario = []

while True:
    print("\n=== MENU DE INVENTARIO ===")
    print("1. Ingresar producto")
    print("2. Quitar producto")
    print("3. Modificar producto")
    print("4. Imprimir inventario")
    print("5. Generar reporte")
    print("6. Salir")

    opcion = input("Elige una opcion: ").strip()

    match opcion:
        case "1":
            utilidades.ingresar_producto(inventario)
        case "2":
            utilidades.quitar_producto(inventario)
        case "3":
            utilidades.modificar_producto(inventario)
        case "4":
            utilidades.imprimir_inventario(inventario)
        case "5":
            utilidades.generar_reporte(inventario)
        case "6":
            print("Saliendo del programa...")
            break
        case _:
            print("Opcion no valida, intenta de nuevo.")
