import os

ARCHIVO_NOTAS = "notas.txt"

def guardar_calificacion(nombre: str, nota1: float, nota2: float, nota3: float) -> None:
    """Calcula el promedio y guarda el registro del estudiante en el archivo."""
    # Validación de datos de entrada
    if not nombre or nota1 < 0 or nota2 < 0 or nota3 < 0:
        print("Datos incorrectos")
        return

    promedio = (nota1 + nota2 + nota3) / 3
    estado = "APROBADO" if promedio >= 7 else "REPROBADO"
    
    # Uso de context manager 'with' para asegurar el cierre automático del archivo
    with open(ARCHIVO_NOTAS, "a", encoding="utf-8") as archivo:
        registro = f"{nombre},{nota1},{nota2},{nota3},{promedio:.2f},{estado}\n"
        archivo.write(registro)
        
    print("Registro guardado")


def listar_calificaciones() -> None:
    """Muestra en pantalla todos los registros de calificaciones guardados."""
    if not os.path.exists(ARCHIVO_NOTAS):
        print("No existen registros")
        return

    print("-" * 70)
    with open(ARCHIVO_NOTAS, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            datos = linea.strip().split(",")
            # Desempaqueta los datos manteniendo el comportamiento exacto original
            print(*(datos))


def mostrar_reporte_estadistico() -> None:
    """Genera un reporte con la cantidad de estudiantes aprobados y reprobados."""
    if not os.path.exists(ARCHIVO_NOTAS):
        print("No existen registros")
        return

    aprobados = 0
    reprobados = 0

    with open(ARCHIVO_NOTAS, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            datos = linea.strip().split(",")
            if datos[5] == "APROBADO":
                aprobados += 1
            else:
                reprobados += 1

    print("Aprobados:", aprobados)
    print("Reprobados:", reprobados)


# --- Flujo de ejecución del Sistema ---
if __name__ == "__main__":
    # Datos de prueba requeridos por la práctica original
    guardar_calificacion("Ana", 8, 9, 10)
    guardar_calificacion("Luis", 5, 6, 4)
    guardar_calificacion("Carlos", 7, 8, 6)
    
    # Despliegue de información
    listar_calificaciones()
    mostrar_reporte_estadistico()