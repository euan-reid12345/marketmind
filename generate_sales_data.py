import csv
import random
from datetime import datetime, timedelta

# Configuration
NUM_ROWS = 500
OUTPUT_FILE = 'retail_sales.csv'

# Data pools
categories = {
    'Electronics': (100, 2000),
    'Apparel': (20, 150),
    'Home': (50, 500),
    'Food': (5, 100),
    'Beauty': (10, 200)
}
regions = ['North', 'South', 'East', 'West', 'Central']
segments = ['Consumer', 'Corporate', 'Home Office']

def generate_data():
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    data = []
    for _ in range(NUM_ROWS):
        category = random.choice(list(categories.keys()))
        min_p, max_p = categories[category]
        
        # Realistic units and sales
        units = random.randint(1, 15)
        price_per_unit = random.uniform(min_p, max_p)
        # Add some randomness to "bulk" discounts
        discount = random.uniform(0.85, 1.0) if units > 5 else 1.0
        sales_amount = round(units * price_per_unit * discount, 2)
        
        # Random date within the last 12 months
        random_days = random.randint(0, 365)
        current_date = (start_date + timedelta(days=random_days)).strftime('%Y-%m-%d')
        
        data.append({
            'date': current_date,
            'product_category': category,
            'region': random.choice(regions),
            'sales_amount': sales_amount,
            'units_sold': units,
            'customer_segment': random.choice(segments)
        })
    return data

def main():
    data = generate_data()
    # Sort by date for a more realistic feel
    data.sort(key=lambda x: x['date'])
    
    with open(OUTPUT_FILE, 'w', newline='') as f:
        if not data:
            return
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)
    
    print(f"Successfully generated {NUM_ROWS} rows in {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
