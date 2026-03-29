
import mysql.connector

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Adi@thyaa06',
    'database': 'bus_booking'
}

def fix_schema():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    
    # 1. Fix Buses Table
    buses_cols = {
        'arrival_time': "TIME NULL",
        'departure_time': "TIME NULL",
        'lower_seats': "INT DEFAULT 20",
        'upper_seats': "INT DEFAULT 20",
        'is_double_decker': "TINYINT(1) DEFAULT 0",
        'seat_layout': "VARCHAR(20) DEFAULT 'Sitting'"
    }
    
    for col, definition in buses_cols.items():
        cursor.execute(f"SHOW COLUMNS FROM buses LIKE '{col}'")
        if not cursor.fetchone():
            print(f"Adding column {col} to buses...")
            cursor.execute(f"ALTER TABLE buses ADD COLUMN {col} {definition}")
        else:
            print(f"Column {col} already exists in buses.")

    # 2. Fix Routes Table
    routes_cols = {
        'arrival_time': "TIME NULL",
        'departure_time': "TIME NULL"
    }
    
    for col, definition in routes_cols.items():
        cursor.execute(f"SHOW COLUMNS FROM routes LIKE '{col}'")
        if not cursor.fetchone():
            print(f"Adding column {col} to routes...")
            cursor.execute(f"ALTER TABLE routes ADD COLUMN {col} {definition}")
        else:
            print(f"Column {col} already exists in routes.")
            
    conn.commit()
    cursor.close()
    conn.close()
    print("Full Schema Fix Complete!")

if __name__ == "__main__":
    fix_schema()
