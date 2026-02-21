import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Generate synthetic online retail data
def generate_customer_transactions(n_customers=2000, start_date='2023-01-01', end_date='2025-01-31'):
    """
    Generate synthetic customer transaction data for retention analysis
    """
    
    start = datetime.strptime(start_date, '%Y-%m-%d')
    end = datetime.strptime(end_date, '%Y-%m-%d')
    date_range = (end - start).days
    
    transactions = []
    
    # Customer segments with different behaviors
    segment_profiles = {
        'Champions': {'n': 200, 'freq_range': (15, 40), 'amount_range': (50, 500), 'churn_prob': 0.05, 'recency_days': (0, 30)},
        'Loyal': {'n': 300, 'freq_range': (10, 25), 'amount_range': (30, 300), 'churn_prob': 0.10, 'recency_days': (0, 45)},
        'Potential': {'n': 250, 'freq_range': (5, 15), 'amount_range': (20, 200), 'churn_prob': 0.25, 'recency_days': (0, 60)},
        'At_Risk': {'n': 300, 'freq_range': (8, 20), 'amount_range': (40, 250), 'churn_prob': 0.60, 'recency_days': (60, 150)},
        'Hibernating': {'n': 250, 'freq_range': (3, 10), 'amount_range': (20, 150), 'churn_prob': 0.70, 'recency_days': (120, 240)},
        'Lost': {'n': 300, 'freq_range': (2, 8), 'amount_range': (15, 100), 'churn_prob': 0.90, 'recency_days': (180, 365)},
        'New': {'n': 400, 'freq_range': (1, 5), 'amount_range': (10, 100), 'churn_prob': 0.40, 'recency_days': (0, 90)}
    }
    
    customer_id = 1
    
    for segment, profile in segment_profiles.items():
        for _ in range(profile['n']):
            # Determine if customer churned
            churned = random.random() < profile['churn_prob']
            
            # Number of transactions
            n_transactions = random.randint(*profile['freq_range'])
            
            # Generate transaction dates
            if churned:
                # Churned customers have older transactions
                last_transaction_days_ago = random.randint(profile['recency_days'][0] + 30, profile['recency_days'][1])
                transaction_end_date = end - timedelta(days=last_transaction_days_ago)
                transaction_period = min(180, (transaction_end_date - start).days)
            else:
                # Active customers have recent transactions
                last_transaction_days_ago = random.randint(*profile['recency_days'])
                transaction_end_date = end - timedelta(days=last_transaction_days_ago)
                transaction_period = (transaction_end_date - start).days
            
            if transaction_period <= 0:
                continue
                
            # Generate transactions
            for _ in range(n_transactions):
                days_offset = random.randint(0, max(1, transaction_period))
                transaction_date = start + timedelta(days=days_offset)
                
                # Transaction amount with some variability
                base_amount = random.uniform(*profile['amount_range'])
                # Add seasonality (higher spending in Nov-Dec)
                if transaction_date.month in [11, 12]:
                    base_amount *= random.uniform(1.2, 1.5)
                
                # Quantity (items per transaction)
                quantity = random.randint(1, 10)
                unit_price = base_amount / quantity
                
                transactions.append({
                    'InvoiceNo': f'INV{random.randint(100000, 999999)}',
                    'StockCode': f'SKU{random.randint(1000, 9999)}',
                    'Description': random.choice(['Product A', 'Product B', 'Product C', 'Product D', 'Product E']),
                    'Quantity': quantity,
                    'InvoiceDate': transaction_date,
                    'UnitPrice': round(unit_price, 2),
                    'CustomerID': customer_id,
                    'Country': random.choice(['United Kingdom', 'Germany', 'France', 'Spain', 'USA']),
                    'TrueSegment': segment,
                    'TrueChurned': churned
                })
            
            customer_id += 1
    
    # Create DataFrame
    df = pd.DataFrame(transactions)
    
    # Add TotalAmount column
    df['TotalAmount'] = df['Quantity'] * df['UnitPrice']
    
    # Sort by date
    df = df.sort_values('InvoiceDate').reset_index(drop=True)
    
    return df

# Generate data
print("Generating synthetic customer transaction data...")
df = generate_customer_transactions(n_customers=2000)

# Save to CSV
output_path = 'online_retail_data.csv'
df.to_csv(output_path, index=False)

print(f"Dataset generated successfully!")
print(f"Total transactions: {len(df):,}")
print(f"Unique customers: {df['CustomerID'].nunique():,}")
print(f"Date range: {df['InvoiceDate'].min()} to {df['InvoiceDate'].max()}")
print(f"Saved to: {output_path}")
print("\nFirst few rows:")
print(df.head(10))
print("\nDataset info:")
print(df.info())