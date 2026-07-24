from dotenv import load_dotenv
import os
import psycopg2

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
print(f"Conectando a: {DATABASE_URL[:50]}...")

try:
    conn = psycopg2.connect(DATABASE_URL, sslmode="require")
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM productos")
    resultado = cursor.fetchone()
    print(f"✅ Conexión exitosa — Productos en BD: {resultado[0]}")
    conn.close()
except Exception as e:
    print(f"❌ Error de conexión: {e}")