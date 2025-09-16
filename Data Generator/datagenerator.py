import pandas as pd
import numpy as np
from datetime import date, timedelta

# Set a seed for reproducibility
np.random.seed(42)

# Define the number of records to generate
num_records = 500

# Define potential values for categorical features
airlines = ['AirUSA', 'FlyHigh', 'TravelGo', 'Oceanic Airlines']
routes = ['JFK-LAX', 'LHR-DXB', 'ORD-MIA', 'SYD-SIN', 'NRT-HNL']
classes = ['Economy', 'Business', 'First']

# Generate random data for each column
flight_ids = [f'F{i+1:04d}' for i in range(num_records)]
random_dates = [date(2025, 9, 1) + timedelta(days=np.random.randint(0, 30)) for _ in range(num_records)]
airline_data = np.random.choice(airlines, num_records)
route_data = np.random.choice(routes, num_records)
class_data = np.random.choice(classes, num_records, p=[0.7, 0.2, 0.1]) # Higher probability for Economy

# Assign distances based on routes
distance_map = {
    'JFK-LAX': 3986, 'LHR-DXB': 5482, 'ORD-MIA': 1920, 'SYD-SIN': 6301, 'NRT-HNL': 6224
}
distances_km = [distance_map[route] for route in route_data]

# Generate realistic seats and passenger numbers
total_seats = np.random.randint(150, 250, num_records)
passengers = np.floor(total_seats * np.random.uniform(0.7, 0.95, num_records)).astype(int)

# Calculate load factor
load_factor = passengers / total_seats

# Determine ticket prices based on class and add some noise
ticket_price_base = {
    'Economy': 250, 'Business': 1500, 'First': 3500
}
ticket_prices = [
    (ticket_price_base[c] * (1 + (np.random.normal(0, 0.1)))) for c in class_data
]

# Generate fuel costs based on distance and add noise
fuel_cost = [(dist * 3 + np.random.normal(0, 1000)) for dist in distances_km]

# Calculate the final flight revenue
flight_revenue = [p * tp for p, tp in zip(passengers, ticket_prices)]

# Create the DataFrame
df = pd.DataFrame({
    'flight_id': flight_ids,
    'airline': airline_data,
    'route': route_data,
    'date': random_dates,
    'distance_km': distances_km,
    'class': class_data,
    'passengers': passengers,
    'total_seats': total_seats,
    'load_factor': load_factor,
    'ticket_price': ticket_prices,
    'fuel_cost': fuel_cost,
    'flight_revenue': flight_revenue
})

# Display the first 5 rows
print(df.head())

# Optionally, save to a CSV file
df.to_csv('dummy_airline_revenue.csv', index=False)
