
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
    
    # Add columns if they don't exist
    cols = {
        'lower_seats': "INT DEFAULT 20",
        'upper_seats': "INT DEFAULT 20",
        'is_double_decker': "TINYINT(1) DEFAULT 0",
        'seat_layout': "VARCHAR(20) DEFAULT 'Sitting'"
    }
    
    for col, definition in cols.items():
        cursor.execute(f"SHOW COLUMNS FROM buses LIKE '{col}'")
        if not cursor.fetchone():
            print(f"Adding column {col}...")
            cursor.execute(f"ALTER TABLE buses ADD COLUMN {col} {definition}")
        else:
            print(f"Column {col} already exists.")
            
    conn.commit()
    cursor.close()
    conn.close()
    print("Schema fixed!")

if __name__ == "__main__":
    fix_schema()
