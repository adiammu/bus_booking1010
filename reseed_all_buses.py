
import mysql.connector

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Adi@thyaa06',
    'database': 'bus_booking'
}

def reseed():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    
    # Disable foreign key checks to truncate easily
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
    
    tables = ['seat_details', 'routes', 'bus_locations', 'buses']
    for table in tables:
        print(f"Truncating {table}...")
        cursor.execute(f"TRUNCATE TABLE {table}")
    
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
    conn.commit()
    cursor.close()
    conn.close()
    print("Database wiped. Now run app.py or a seeding script to populate.")

if __name__ == "__main__":
    reseed()
    # After wiping, we could import app and run ensure_sample_bus_inventory, 
    # but running app.py is easier.
