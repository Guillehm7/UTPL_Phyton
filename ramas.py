from pymongo import MongoClient

def ejecutar_flujo_nosql():
    print("--- INICIANDO CONFIGURACIÓN NOSQL EN RAMA RAMADOS ---")

    # 1. Conexión (Asumiendo MongoDB en localhost puerto 27017)
    # Si no tienes Mongo instalado, esta línea fallará, pero es el código estándar experto.
    try:
        client = MongoClient('localhost', 27017)
        db = client['ciudad_db_nosql']
        coleccion_clinicas = db['clinicas']
        coleccion_parques = db['parques']
    except Exception as e:
        print(f"Error de conexión: {e}")
        return

    # 2. Definición de Documentos e Inserción
    # Nota la estructura flexible (listas, diccionarios anidados)
    clinicas_docs = [
        {
            "nombre": "Clínica Futuro",
            "servicios": ["Radiología", "Laboratorio", "General"],
            "contacto": {"telefono": "555-0101", "email": "contacto@futuro.com"},
            "privada": True
        },
        {
            "nombre": "Sanatorio Los Andes",
            "servicios": ["Cirugía", "Hospitalización"],
            "contacto": {"telefono": "555-0202"},
            "privada": True,
            "convenios_seguros": ["SeguroA", "SeguroB"] # Campo extra que no tendría la otra clínica
        }
    ]

    parques_docs = [
        {
            "nombre": "Mundo Aventura",
            "categoria": "Temático",
            "atracciones": ["Montaña Rusa", "Casa del Terror"],
            "abierto_fin_semana": True
        },
        {
            "nombre": "Jardín Botánico del Sur",
            "categoria": "Educativo/Natural",
            "especies_destacadas": ["Orquídeas", "Bonsais"],
            "visitas_guiadas": True
        }
    ]

    # Insertar documentos (Limpiamos primero para evitar duplicados en pruebas)
    coleccion_clinicas.delete_many({})
    coleccion_parques.delete_many({})
    
    coleccion_clinicas.insert_many(clinicas_docs)
    coleccion_parques.insert_many(parques_docs)
    
    print("Documentos NoSQL insertados correctamente.")

    # 3. Consultas a la Base de Datos (Queries NoSQL)
    
    print("\n--- CONSULTA 1: Clínicas que ofrecen servicio de Laboratorio ---")
    # Buscamos dentro del array 'servicios'
    filtro_clinica = {"servicios": "Laboratorio"} 
    for doc in coleccion_clinicas.find(filtro_clinica):
        print(f"Clínica: {doc['nombre']} | Contacto: {doc['contacto']['telefono']}")

    print("\n--- CONSULTA 2: Parques de categoría 'Temático' ---")
    filtro_parque = {"categoria": "Temático"}
    for doc in coleccion_parques.find(filtro_parque):
        print(f"Parque: {doc['nombre']} | Atracciones: {doc['atracciones']}")

if __name__ == "__main__":
    ejecutar_flujo_nosql()