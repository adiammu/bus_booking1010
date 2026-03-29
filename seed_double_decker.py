
import mysql.connector
import json
import random
from datetime import datetime, timedelta

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Adi@thyaa06',
    'database': 'bus_booking'
}

def seed():
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor(dictionary=True)
    
    routes = [
        ("Mumbai", "Pune"),
        ("Bangalore", "Chennai"),
        ("Hyderabad", "Bangalore"),
        ("Delhi", "Jaipur")
    ]
    
    bus_names = ["SkyDeck Express", "MegaCruise Double", "TwinLevel Luxury", "VistaVibe Deck"]
    operators = ["SkyLine Travels", "DeckDrive", "UpperLower Connect", "DoubleRide"]
    
    travel_date = datetime.now().date() + timedelta(days=1)
    
    for i in range(len(routes)):
        source, dest = routes[i]
        bus_name = f"{bus_names[i]} ({source}-{dest})"
        operator = operators[i]
        
        # Insert Double Decker Bus
        lower_seats = 20
        upper_seats = 20
        seats_total = lower_seats + upper_seats
        
        cursor.execute("""
            INSERT INTO buses (
                bus_name, bus_type, source, destination, travel_date,
                departure_time, arrival_time, price, seats_total, 
                is_double_decker, seat_layout, lower_seats, upper_seats,
                operator, rating, amenities
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            bus_name, "AC", source, dest, travel_date,
            "10:00:00", "14:00:00", 850.00, seats_total,
            1, "Sitting", lower_seats, upper_seats,
            operator, 4.8, json.dumps(["WiFi", "Charging", "Water", "AC", "Entertainment"])
        ))
        
        bus_id = cursor.lastrowid
        
        # Add Routes
        cursor.execute("INSERT INTO routes (bus_id, stop_name, stop_order) VALUES (%s, %s, %s)", (bus_id, source, 1))
        cursor.execute("INSERT INTO routes (bus_id, stop_name, stop_order) VALUES (%s, %s, %s)", (bus_id, dest, 2))
        
        # Add Seat Details
        # Lower Deck (Sitting)
        for s in range(1, lower_seats + 1):
            cursor.execute("""
                INSERT INTO seat_details (bus_id, seat_number, seat_type, deck, price_modifier)
                VALUES (%s, %s, %s, %s, %s)
            """, (bus_id, f"L{s}", "Seater", "Lower", 1.0))
            
        # Upper Deck (Sleeper)
        for s in range(1, upper_seats + 1):
            cursor.execute("""
                INSERT INTO seat_details (bus_id, seat_number, seat_type, deck, price_modifier)
                VALUES (%s, %s, %s, %s, %s)
            """, (bus_id, f"U{s}", "Sleeper", "Upper", 1.2))
            
    conn.commit()
    cursor.close()
    conn.close()
    print("Seeded 4 Double Decker buses successfully!")

if __name__ == "__main__":
    seed()
