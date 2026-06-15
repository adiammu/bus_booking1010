#!/usr/bin/env python3
"""Initialize admin_users table"""
import mysql.connector
import os
from werkzeug.security import generate_password_hash

# Database configuration
DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', 'Adi@thyaa06'),
    'database': os.environ.get('DB_NAME', 'bus_booking')
}

def init_admin_table():
    """Create admin_users table and insert default admin"""
    try:
        db = mysql.connector.connect(**DB_CONFIG)
        cursor = db.cursor()
        
        # Create admin_users table
        create_table_sql = """
        CREATE TABLE IF NOT EXISTS admin_users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            password VARCHAR(255) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        
        cursor.execute(create_table_sql)
        print("✓ admin_users table created successfully")
        
        # Check if default admin exists
        cursor.execute("SELECT COUNT(*) FROM admin_users WHERE username = 'admin'")
        result = cursor.fetchone()
        
        if result[0] == 0:
            # Insert default admin user
            # Password: admin123
            default_password_hash = generate_password_hash('admin123')
            insert_sql = """
            INSERT INTO admin_users (username, password, email) 
            VALUES (%s, %s, %s)
            """
            cursor.execute(insert_sql, ('admin', default_password_hash, 'admin@bushub.com'))
            db.commit()
            print("✓ Default admin user created")
            print("  Username: admin")
            print("  Password: admin123")
        else:
            print("✓ Admin user already exists")
        
        cursor.close()
        db.close()
        print("\n✓ Database initialization successful!")
        return True
        
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

if __name__ == '__main__':
    init_admin_table()
