from db import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM proizvodi_sirovi;")
broj_proizvoda = cursor.fetchone()[0]

print(f"Konekcija radi. Trenutno ima {broj_proizvoda} proizvoda u tabeli.")

cursor.close()
conn.close()