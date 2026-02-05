import psycopg2
import os

def get_connection():
    return psycopg2.connect(
        host="localhost",
        database="kabi",
        user="postgres",
        password=os.getenv("DB_PASSWORD")
    )
