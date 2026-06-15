#!/usr/bin/env python
"""Create missing database tables"""

import mysql.connector
import os

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Adi@thyaa06',
    'database': 'bus_booking'
}

def create_missing_tables():
    """Create the site_ratings table if it doesn't exist"""
    try:
        db = mysql.connector.connect(**DB_CONFIG)
        cursor = db.cursor()
        
        # Create site_ratings table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS site_ratings (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT NOT NULL,
            rating INT NOT NULL CHECK (rating >= 1 AND rating <= 5),
            review TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id),
            UNIQUE KEY unique_user_rating (user_id)
        );
        """
        
        cursor.execute(create_table_query)
        db.commit()
        print("✓ Successfully created site_ratings table")
        
        cursor.close()
        db.close()
        return True
        
    except mysql.connector.Error as err:
        print(f"✗ Database error: {err}")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

if __name__ == "__main__":
    if create_missing_tables():
        print("\n✓ All missing tables have been created successfully!")
    else:
        print("\n✗ Failed to create missing tables")
