# Control de Inventario

Proyecto Integrador Final de Fundamentos de Programación (Tecnológico de Mexicali).

## Datos del alumno

- **Nombre:** Leonardo Madueño Mariscal
- **Carrera:** Ingeniería en Sistemas Computacionales
- **Fecha de entrega:** 07/12/26

## Descripción del proyecto

Programa en Python que lleva el control de un inventario de productos. El usuario puede dar de alta productos, eliminarlos, modificarlos, ver el inventario completo y generar un reporte de ventas con las fechas, los totales ganados y las utilidades obtenidas. Todo se maneja desde un menú con 6 opciones que se repite hasta que el usuario decide salir.

Cada producto guarda su clave, nombre, cantidad disponible, costo y precio de venta. La utilidad de cada producto se calcula así:

```
utilidad = (precio - costo) * unidades vendidas
```

## Qué usa el programa

- **Clase `Producto`:** agrupa los datos de cada producto (clave, nombre, cantidad, costo y precio).
- **Lista:** el inventario completo se guarda en una lista de objetos `Producto`.
- **`input()` y validaciones:** pide los datos al usuario y valida que sean números válidos y no negativos, usando `try/except`.
- **`if/elif/else`:** por ejemplo, para clasificar si un producto está agotado, con bajo stock o con suficiente existencia.
- **`while` y `for`:** para los menús, las validaciones de entrada y para recorrer el inventario.
- **Librería `datetime`:** para poner la fecha y hora en que se generó el reporte.
- **`print()` y f-strings:** para mostrar el inventario, los mensajes y el reporte final.

## Cómo ejecutarlo

1. Instala Python 3.
2. Descarga `main.py` y `utilidades.py` (deben estar en la misma carpeta).
3. Ejecuta en la terminal:

```
python main.py
```

4. Elige una opción del menú (1 al 6) y sigue las instrucciones en pantalla.

## Ejemplo de ejecución

Las capturas de pantalla están en la carpeta `capturas/`.

## Declaración de uso de IA

Usé Claude (Anthropic) y Gemini como apoyo para este proyecto. Me ayudó a hacer los diagramas de flujo en Mermaid, a revisar que mi código cumpliera con los requisitos del proyecto (como que las funciones tuvieran retorno de valor) y a corregir algunos detalles del código. Adjunto los prompts usados en la carpeta `/prompts`.


---

## Video exposición en DRIVE
https://drive.google.com/file/d/1SPbtORL59mihfB1GnASJFX8H7AEmsfGZ/view?usp=sharing
