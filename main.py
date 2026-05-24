import psycopg2

def conectar():
    return psycopg2.connect(
        host="localhost",
        database="tarea1",
        user="postgres",
        password="CMPUNK777"
    )

def crear_tabla():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alumno (
        id SERIAL PRIMARY KEY,
        carnet VARCHAR(15) UNIQUE NOT NULL,
        nombre VARCHAR(100) NOT NULL,
        apellido VARCHAR(100) NOT NULL,
        carrera VARCHAR(150),
        email VARCHAR(150),
        telefono VARCHAR(20),
        fecha_registro DATE DEFAULT CURRENT_DATE
    );
    """)

    conn.commit()
    cursor.close()
    conn.close()

def agregar():
    conn = conectar()
    cursor = conn.cursor()

    carnet = input("Carnet: ")
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    carrera = input("Carrera: ")
    email = input("Email: ")
    telefono = input("Telefono: ")

    cursor.execute("""
        INSERT INTO alumno (carnet, nombre, apellido, carrera, email, telefono)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (carnet, nombre, apellido, carrera, email, telefono))

    conn.commit()
    cursor.close()
    conn.close()

    print("Alumno agregado")

def listar():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM alumno")
    alumnos = cursor.fetchall()

    for a in alumnos:
        print(a)

    cursor.close()
    conn.close()

def modificar():
    conn = conectar()
    cursor = conn.cursor()

    carnet = input("Carnet del alumno a modificar: ")
    nombre = input("Nuevo nombre: ")
    apellido = input("Nuevo apellido: ")

    cursor.execute("""
        UPDATE alumno
        SET nombre=%s, apellido=%s
        WHERE carnet=%s
    """, (nombre, apellido, carnet))

    conn.commit()
    cursor.close()
    conn.close()

    print("Alumno actualizado")

def eliminar():
    conn = conectar()
    cursor = conn.cursor()

    carnet = input("Carnet a eliminar: ")

    cursor.execute("DELETE FROM alumno WHERE carnet=%s", (carnet,))
    conn.commit()

    cursor.close()
    conn.close()

    print("Alumno eliminado")

def menu():
    crear_tabla()

    while True:
        print("\n--- MENU ---")
        print("1. Agregar alumno")
        print("2. Listar alumnos")
        print("3. Modificar alumno")
        print("4. Eliminar alumno")
        print("5. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            agregar()
        elif opcion == "2":
            listar()
        elif opcion == "3":
            modificar()
        elif opcion == "4":
            eliminar()
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opcion invalida")

menu()
