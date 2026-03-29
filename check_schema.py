
import mysql.connector

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Adi@thyaa06',
    'database': 'bus_booking'
}

def check_schema():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    
    cursor.execute("DESCRIBE buses")
    columns = [row[0] for row in cursor.fetchall()]
    print("Buses table columns:", columns)
    
    cursor.execute("DESCRIBE bookings")
    columns = [row[0] for row in cursor.fetchall()]
    print("Bookings table columns:", columns)
    
    cursor.close()
    conn.close()

if __name__ == "__main__":
    check_schema()
