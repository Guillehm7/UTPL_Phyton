import sqlite3

def ejecutar_flujo_relacional():
    # 1. Conexión a la base de datos (se crea el archivo si no existe)
    conexion = sqlite3.connect('entidades_ciudad.db')
    cursor = conexion.cursor()

    print("--- INICIANDO CONFIGURACIÓN SQL EN RAMA MAIN ---")

    # 2. Creación de Tablas (DDL)
    # Tabla Clínicas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clinicas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            especialidad TEXT,
            direccion TEXT,
            capacidad INTEGER,
            tiene_urgencias INTEGER
        )
    ''')

    # Tabla Parques
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS parques (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            tipo TEXT,
            ubicacion TEXT,
            area_hectareas REAL,
            aforo_maximo INTEGER
        )
    ''')

    # 3. Inserción de Datos (DML)
    # Datos de clínicas
    clinicas_data = [
        ('Clínica Santa María', 'Cardiología', 'Av. Principal 123', 50, 1),
        ('Centro de Salud Vital', 'Pediatría', 'Calle Los Pinos 45', 20, 0),
        ('Hospital del Valle', 'Traumatología', 'Vía Interoceánica Km 10', 120, 1)
    ]
    cursor.executemany('INSERT INTO clinicas (nombre, especialidad, direccion, capacidad, tiene_urgencias) VALUES (?,?,?,?,?)', clinicas_data)

    # Datos de parques
    parques_data = [
        ('Parque Central', 'Urbano', 'Centro Histórico', 5.5, 2000),
        ('AquaDivertido', 'Acuático', 'Vía a la Costa', 12.0, 5000),
        ('Reserva Bosque Verde', 'Natural', 'Periferia Norte', 150.0, 500)
    ]
    cursor.executemany('INSERT INTO parques (nombre, tipo, ubicacion, area_hectareas, aforo_maximo) VALUES (?,?,?,?,?)', parques_data)
    
    conexion.commit() # Guardar cambios
    print("Datos insertados correctamente.")

    # 4. Consultas a la Base de Datos (Queries)
    print("\n--- CONSULTA 1: Clínicas con servicio de Urgencias ---")
    cursor.execute("SELECT nombre, especialidad FROM clinicas WHERE tiene_urgencias = 1")
    for fila in cursor.fetchall():
        print(f"Clínica: {fila[0]} | Especialidad: {fila[1]}")

    print("\n--- CONSULTA 2: Parques con aforo mayor a 1000 personas ---")
    cursor.execute("SELECT nombre, tipo, aforo_maximo FROM parques WHERE aforo_maximo > 1000")
    for fila in cursor.fetchall():
        print(f"Parque: {fila[0]} ({fila[1]}) | Aforo: {fila[2]}")

    # Cerrar conexión
    conexion.close()

if __name__ == "__main__":
    ejecutar_flujo_relacional()