
import biblioteca_keydb as biblioteca
# --------------------------------------------------

import os

def limpiar_consola():
    
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_libro(libro):
    
    id, titulo, autor, genero, leido_int = libro
    estado = "✅ Leído" if leido_int == 1 else "No Leído"
   
    print(f"| {id:<8} | {titulo:<40} | {autor:<25} | {genero:<15} | {estado:<10} |")

def mostrar_encabezado():
    """Muestra el encabezado de la tabla de libros."""
    print("-" * 120)
    print(f"| {'ID':<8} | {'Título':<40} | {'Autor':<25} | {'Género':<15} | {'Estado':<10} |")
    print("-" * 120)

def listar_libros(libros):
    """Muestra una lista de libros en formato de tabla."""
    if not libros:
        print("\n😔 No hay libros registrados que coincidan con la búsqueda.")
        return

    mostrar_encabezado()
    for libro in libros:
        mostrar_libro(libro)
    print("-" * 120)

def agregar_nuevo_libro():
    """Pide al usuario los datos y agrega un nuevo libro."""
    limpiar_consola()
    print(" **AGREGAR NUEVO LIBRO**")
    titulo = input("Título del libro: ").strip()
    autor = input("Autor: ").strip()
    genero = input("Género: ").strip()

    while True:
        estado_str = input("¿El libro está leído? (s/n): ").strip().lower()
        if estado_str in ['s', 'si', '1']:
            leido = 1
            break
        elif estado_str in ['n', 'no', '0']:
            leido = 0
            break
        else:
            print("Entrada inválida. Por favor, ingrese 's' (sí) o 'n' (no).")

    if biblioteca.agregar_libro(titulo, autor, genero, leido):
        print("\n Libro agregado exitosamente (KeyDB/Redis).")
    else:
        print("\n Error al agregar el libro.")

def actualizar_informacion_libro():
    """Permite al usuario modificar los datos de un libro por ID."""
    limpiar_consola()
    print(" **ACTUALIZAR INFORMACIÓN DE UN LIBRO**")
    libros = biblioteca.obtener_todos_los_libros()
    if not libros:
        print("😔 No hay libros para actualizar.")
        return

    listar_libros(libros)

    
    libro_id = input("\nIngrese el ID del libro a actualizar: ").strip()
    
    libro_actual = next((lib for lib in libros if lib[0] == libro_id), None)
    if not libro_actual:
        print(f" No se encontró un libro con el ID {libro_id}. Asegúrese de ingresar el ID correcto.")
        return

    print("\n--- Deje el campo en blanco para mantener el valor actual ---")
    
    nuevo_titulo = input(f"Nuevo Título (Actual: {libro_actual[1]}): ").strip() or libro_actual[1]
    nuevo_autor = input(f"Nuevo Autor (Actual: {libro_actual[2]}): ").strip() or libro_actual[2]
    nuevo_genero = input(f"Nuevo Género (Actual: {libro_actual[3]}): ").strip() or libro_actual[3]
    
    estado_actual = "Leído" if libro_actual[4] == 1 else "No leído"
    nuevo_estado_str = input(f"Nuevo Estado (Actual: {estado_actual}. Ingrese s/n o dejar en blanco): ").strip().lower()

    if nuevo_estado_str in ['s', 'si', '1']:
        nuevo_leido = 1
    elif nuevo_estado_str in ['n', 'no', '0']:
        nuevo_leido = 0
    else:
        nuevo_leido = libro_actual[4]

    if biblioteca.actualizar_libro(libro_id, nuevo_titulo, nuevo_autor, nuevo_genero, nuevo_leido):
        print(f"\n Libro con ID {libro_id} actualizado exitosamente.")
    else:
        print(f"\n No se pudo actualizar el libro con ID {libro_id}.")

def eliminar_libro_existente():
    """Permite al usuario eliminar un libro por ID."""
    limpiar_consola()
    print("🗑️ **ELIMINAR LIBRO EXISTENTE**")
    libros = biblioteca.obtener_todos_los_libros()
    if not libros:
        print("😔 No hay libros para eliminar.")
        return

    listar_libros(libros)

    libro_id = input("\nIngrese el ID del libro a ELIMINAR: ").strip()

    confirmacion = input(f"¿Está seguro de eliminar el libro con ID {libro_id}? (s/n): ").strip().lower()
    if confirmacion == 's':
        if biblioteca.eliminar_libro(libro_id):
            print(f"\n Libro con ID {libro_id} eliminado exitosamente.")
        else:
            print(f"\n No se encontró o no se pudo eliminar el libro con ID {libro_id}.")
    else:
        print("\nOperación cancelada.")

def ver_listado_libros():
    """Muestra todos los libros en la base de datos."""
    limpiar_consola()
    print("📖 **LISTADO COMPLETO DE LIBROS**")
    libros = biblioteca.obtener_todos_los_libros()
    listar_libros(libros)

def buscar_libros_por_criterio():
    """Permite buscar libros por título, autor o género."""
    limpiar_consola()
    print("🔍 **BUSCAR LIBROS**")
    termino = input("Ingrese Título, Autor o Género para buscar: ").strip()

    if not termino:
        print("Por favor, ingrese un término de búsqueda.")
        return

    libros = biblioteca.buscar_libros(termino)
    print(f"\nResultados de la búsqueda para: '{termino}'")
    listar_libros(libros)

def mostrar_menu():
    """Muestra el menú principal de la aplicación."""
    print("\n--- 📚 **GESTOR DE BIBLIOTECA PERSONAL (KeyDB/Redis)** 📚 ---")
    print("1. ➕ Agregar nuevo libro")
    print("2. 📝 Actualizar información de un libro")
    print("3. 🗑️ Eliminar libro existente")
    print("4. 📋 Ver listado de libros")
    print("5. 🔍 Buscar libros (por Título, Autor o Género)")
    print("6. 🚪 Salir")
    print("-" * 55)

def main():
    """Función principal de la aplicación CLI."""
    biblioteca.inicializar_db() 

    while True:
        mostrar_menu()
        opcion = input("Ingrese su opción (1-6): ").strip()

        if opcion == '1':
            agregar_nuevo_libro()
        elif opcion == '2':
            actualizar_informacion_libro()
        elif opcion == '3':
            eliminar_libro_existente()
        elif opcion == '4':
            ver_listado_libros()
        elif opcion == '5':
            buscar_libros_por_criterio()
        elif opcion == '6':
            print("\n👋 ¡Gracias por usar el Gestor de Biblioteca! Saliendo del programa.")
            break
        else:
            print("\n Opción inválida. Por favor, ingrese un número del 1 al 6.")
        
        if opcion in ['1', '2', '3', '4', '5']:
            input("\nPresione Enter para continuar...")
            limpiar_consola()

if __name__ == "__main__":
    main()