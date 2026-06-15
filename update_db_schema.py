import mysql.connector
import os

DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', 'Adi@thyaa06'),
    'database': os.environ.get('DB_NAME', 'bus_booking')
}

try:
    db = mysql.connector.connect(**DB_CONFIG)
    cursor = db.cursor()
    
    # Check current enum values
    cursor.execute("SELECT COLUMN_TYPE FROM INFORMATION_SCHEMA.COLUMNS WHERE TABLE_NAME='bookings' AND COLUMN_NAME='status'")
    result = cursor.fetchone()
    print(f"Current status column: {result[0]}")
    
    # Modify the enum to include 'pending'
    try:
        cursor.execute("""
            ALTER TABLE bookings 
            MODIFY COLUMN status ENUM('confirmed', 'pending', 'cancelled') DEFAULT 'pending'
        """)
        db.commit()
        print("✓ Successfully updated bookings table with 'pending' status!")
    except Exception as e:
        print(f"Status: {e}")
        db.rollback()
    
    cursor.close()
    db.close()
    print("Database update completed!")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
