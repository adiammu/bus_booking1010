#!/usr/bin/env python3
"""Fix booking_id column size"""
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
    
    # Increase booking_id column size
    cursor.execute("ALTER TABLE bookings MODIFY COLUMN booking_id VARCHAR(50)")
    db.commit()
    print("✓ Updated booking_id column to VARCHAR(50)")
    
    cursor.close()
    db.close()
except Exception as e:
    print(f"✗ Error: {e}")
