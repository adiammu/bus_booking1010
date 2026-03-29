import mysql.connector
import json
from datetime import datetime, timedelta

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Adi@thyaa06',
    'database': 'bus_booking'
}

def add_sample_buses():
    db = mysql.connector.connect(**DB_CONFIG)
    cursor = db.cursor()

    travel_date = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
    
    # Add a Double Decker bus
    cursor.execute("""
        INSERT INTO buses (bus_name, source, destination, stops, departure_time, arrival_time, travel_date, price, seats_total, bus_type, amenities, rating, operator, is_double_decker, seat_layout)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        "SkyHigh Double Decker", "Kochi", "Bangalore", 
        json.dumps(["Kochi", "Thrissur", "Palakkad", "Bangalore"]),
        "22:00:00", "08:00:00", travel_date, 1800.00, 48, "Double Decker",
        json.dumps(["WiFi", "Charging", "Water", "Entertainment"]),
        4.8, "SkyDeck", 1, "Sitting"
    ))
    bus_id = cursor.lastrowid
    
    # Add seats for it
    for i in range(1, 49):
        deck = "Upper" if i > 24 else "Lower"
        cursor.execute("INSERT INTO seat_details (bus_id, seat_number, seat_type, deck) VALUES (%s, %s, %s, %s)", (bus_id, str(i), "Seater", deck))

    # Add a Sleeper bus
    cursor.execute("""
        INSERT INTO buses (bus_name, source, destination, stops, departure_time, arrival_time, travel_date, price, seats_total, bus_type, amenities, rating, operator, is_double_decker, seat_layout)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (
        "Dreamliner Sleeper", "Kochi", "Bangalore",
        json.dumps(["Kochi", "Thrissur", "Coimbatore", "Bangalore"]),
        "21:00:00", "07:00:00", travel_date, 2200.00, 32, "Sleeper",
        json.dumps(["WiFi", "Charging", "Water", "Blanket", "Pillow"]),
        4.9, "DreamWays", 0, "Sleeper"
    ))
    bus_id = cursor.lastrowid

    # Add seats for it
    for i in range(1, 33):
        cursor.execute("INSERT INTO seat_details (bus_id, seat_number, seat_type, deck) VALUES (%s, %s, %s, %s)", (bus_id, str(i), "Sleeper", "Lower"))

    db.commit()
    cursor.close()
    db.close()
    print("Sample buses added successfully!")

if __name__ == "__main__":
    add_sample_buses()
