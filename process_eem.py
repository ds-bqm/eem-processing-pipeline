import os
import glob
import re

import numpy as np


# Generación y asisgnación de carpetas de entrada y salida

CARPETA_ENTRADA = "Mediciones"
CARPETA_SALIDA = "Procesados"

# Crear la carpeta de salida si no existe
os.makedirs(CARPETA_SALIDA, exist_ok=True)


# Función para ordenar los archivos de manera natural 

def clave_orden_natural(ruta):

    nombre = os.path.basename(ruta)

    # Permite ordenar correctamente:
    # 1.csv, 2.csv, 3.csv, ..., 10.csv, 11.csv
    return [
        int(parte) if parte.isdigit() else parte.lower()
        for parte in re.split(r"(\d+)", nombre)
    ]


# Función para procesar un archivo CSV y generar el archivo de salida

def procesar_archivo(ruta_csv):

    nombre_csv = os.path.basename(ruta_csv)

    print(f"Procesando: {nombre_csv}")

    # Equivalente aproximado en MATLAB:
    #
    # B = importdata('11.csv', ',', 2);
    # data = B.data;
    #
    # skip_header=2 ignora las dos primeras filas.

    data = np.genfromtxt(
        ruta_csv,
        delimiter=",",
        skip_header=2,
        dtype=float,
        autostrip=True,
        encoding="utf-8-sig"
    )

    # Asegurar que data siempre sea una matriz 2D
    if data.ndim == 1:
        data = data.reshape(1, -1)


    # Eliminar columnas completamente vacías al final
    # 
    #
    # Esto sirve cuando el CSV termina con una coma y
    # aparece una columna adicional llena de NaN.
    #
    # No elimina columnas vacías intermedias porque eso
    # cambiaría las posiciones de las columnas.

    while (
        data.shape[1] > 0
        and np.all(np.isnan(data[:, -1]))
    ):
        data = data[:, :-1]

   # Comprobar si hay valores vacíos o no numéricos en la matriz de datos

    if np.isnan(data).any():

        fila, columna = np.argwhere(np.isnan(data))[0]

        raise ValueError(
            f"El archivo {nombre_csv} contiene un valor vacío "
            f"o no numérico en la fila {fila + 3}, "
            f"columna {columna + 1}."
        )

    # Obtener dimensiones, igual que MATLAB:
    #
    # [m,n] = size(data);

    m, n = data.shape

    print(f"  Matriz original: {m} filas × {n} columnas")

    # --------------------------------------------------
    # Seleccionar las columnas pares de MATLAB
    # --------------------------------------------------
    #
    # MATLAB:
    #
    # M = 2:2:n;
    # datos = data(:, M);
    #
    # MATLAB comienza a contar desde 1:
    # columnas 2, 4, 6, 8...
    #
    # Python comienza a contar desde 0:
    # índices 1, 3, 5, 7...

    datos = data[:, 1::2]

    print(
        f"  Matriz de intensidades: "
        f"{datos.shape[0]} filas × {datos.shape[1]} columnas"
    )

    # Obtener el nombre del CSV sin la extensión
    #
    # Por ejemplo:
    # 11.csv → 11

    nombre = os.path.splitext(nombre_csv)[0]

    # Nombre del archivo generado:
    #
    # 11.csv → cal11.txt

    nombre_salida = f"cal{nombre}"

    archivo_salida = os.path.join(
        CARPETA_SALIDA,
        nombre_salida + ".txt"
    )

  # Guardar la matriz de intensidades en un archivo de texto

    np.savetxt(
        archivo_salida,
        datos,
        fmt="%16.7e",
        delimiter=""
    )

    print(f"  Guardado: {archivo_salida}\n")

    return nombre_salida


def main():

    # Buscar todos los archivos CSV en la carpeta de entrada
    archivos = glob.glob(
        os.path.join(CARPETA_ENTRADA, "*.csv")
    )

    # Ordenar numéricamente los nombres
    archivos = sorted(
        archivos,
        key=clave_orden_natural
    )

    print(f"Se encontraron {len(archivos)} archivos CSV.\n")

    # Procesar cada archivo CSV y generar los archivos de salida
    nombres_generados = []

    for archivo in archivos:

        try:

            nombre_generado = procesar_archivo(archivo)

            nombres_generados.append(nombre_generado)

        except Exception as error:

            print(
                f"ERROR procesando {os.path.basename(archivo)}:"
            )

            print(error)
            print()

    # Crear un archivo de texto con la lista de archivos generados (calfiles.txt)
    archivo_lista = os.path.join(
        CARPETA_SALIDA,
        "calfiles.txt"
    )

    with open(
        archivo_lista,
        "w",
        encoding="utf-8",
        newline="\n"
    ) as archivo:

        for nombre in nombres_generados:
            archivo.write(nombre + ".txt" + "\n")

    # Mostrar resumen del proceso
    print("----------------------------------------")
    print("Proceso finalizado.")
    print(f"Archivos generados: {len(nombres_generados)}")
    print(f"Carpeta de salida: {CARPETA_SALIDA}")
    print(f"Lista creada: {archivo_lista}")
    print("----------------------------------------")

if __name__ == "__main__":
    main()



# Hecho por Daniel Saud Allendes / 28-07-2026
