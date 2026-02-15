import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

np.random.seed(42)
os.makedirs('data/raw', exist_ok=True)

# Generate 5000 customers
customers = []
for i in range(1, 5001):
    customers.append({
        'customer_id': i,
        'name': f'Customer_{i}',
        'email': f'cust{i}@email.com' if random.random() > 0.05 else None,
        'city': random.choice(['Mumbai', 'Delhi', 'Bangalore']) if random.random() > 0.03 else None,
        'signup_date': (datetime(2023,1,1) + timedelta(days=random.randint(0,365))).strftime('%Y-%m-%d')
    })

pd.DataFrame(customers).to_csv('data/raw/customers.csv', index=False)
print(f"✅ Created 5000 customers")
