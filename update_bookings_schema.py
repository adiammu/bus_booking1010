#!/usr/bin/env python3
"""Update bookings table schema with missing columns"""
import mysql.connector
import os

# Database configuration
DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', 'Adi@thyaa06'),
    'database': os.environ.get('DB_NAME', 'bus_booking')
}

def update_bookings_schema():
    """Add missing columns to bookings table"""
    try:
        db = mysql.connector.connect(**DB_CONFIG)
        cursor = db.cursor()
        
        # Get existing columns
        cursor.execute("""
            SELECT COLUMN_NAME
            FROM information_schema.COLUMNS
            WHERE TABLE_SCHEMA = DATABASE()
              AND TABLE_NAME = 'bookings'
        """)
        
        existing_columns = {row[0] for row in cursor.fetchall()}
        print(f"✓ Current bookings columns: {existing_columns}")
        
        # Add missing columns
        missing_columns = [
            ('entertainment_items', "JSON NULL COMMENT 'Optional entertainment items'"),
            ('food_items', "JSON NULL COMMENT 'Optional food items'"),
            ('created_at', "TIMESTAMP DEFAULT CURRENT_TIMESTAMP"),
            ('last_updated', "TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP"),
        ]
        
        for col_name, col_type in missing_columns:
            if col_name not in existing_columns:
                alter_sql = f"ALTER TABLE bookings ADD COLUMN {col_name} {col_type}"
                try:
                    cursor.execute(alter_sql)
                    db.commit()
                    print(f"✓ Added column: {col_name}")
                except mysql.connector.Error as e:
                    print(f"✗ Error adding {col_name}: {e}")
                    db.rollback()
            else:
                print(f"✓ Column {col_name} already exists")
        
        # Change payment_method to VARCHAR(50) if it's an ENUM
        cursor.execute("""
            SELECT COLUMN_TYPE
            FROM information_schema.COLUMNS
            WHERE TABLE_SCHEMA = DATABASE()
              AND TABLE_NAME = 'bookings'
              AND COLUMN_NAME = 'payment_method'
        """)
        
        result = cursor.fetchone()
        if result and 'enum' in result[0].lower():
            try:
                cursor.execute("""
                    ALTER TABLE bookings MODIFY COLUMN payment_method VARCHAR(50)
                """)
                db.commit()
                print("✓ Changed payment_method from ENUM to VARCHAR(50)")
            except mysql.connector.Error as e:
                print(f"✗ Error modifying payment_method: {e}")
                db.rollback()
        
        # Add 'pending' status if not in enum
        cursor.execute("""
            SELECT COLUMN_TYPE
            FROM information_schema.COLUMNS
            WHERE TABLE_SCHEMA = DATABASE()
              AND TABLE_NAME = 'bookings'
              AND COLUMN_NAME = 'status'
        """)
        
        result = cursor.fetchone()
        if result and "ENUM" in result[0]:
            if "pending" not in result[0]:
                try:
                    cursor.execute("""
                        ALTER TABLE bookings MODIFY COLUMN status ENUM('pending', 'confirmed', 'cancelled') DEFAULT 'confirmed'
                    """)
                    db.commit()
                    print("✓ Added 'pending' status to status enum")
                except mysql.connector.Error as e:
                    print(f"✗ Error modifying status enum: {e}")
                    db.rollback()
        
        cursor.close()
        db.close()
        print("\n✓ Bookings table schema updated successfully!")
        
    except mysql.connector.Error as e:
        print(f"✗ Database connection error: {e}")
    except Exception as e:
        print(f"✗ Unexpected error: {e}")

if __name__ == "__main__":
    update_bookings_schema()
