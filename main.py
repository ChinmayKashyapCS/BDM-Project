import pandas as pd
import random
from datetime import date, timedelta

# --- 1. Production Metrics Data ---
def generate_production_data(num_rows):
    data= []
    start_date = date(2025, 1, 1)
    raw_materials = ['Coconut', 'Palm Kernel', 'Sunflower Seeds', 'Groundnut']
    
    for i in range(num_rows):
        current_date = start_date + timedelta(days=i)
        material = random.choice(raw_materials)
        qty_used = round(random.uniform(200, 300), 1)
        oil_output = round(qty_used * random.uniform(0.4, 0.6), 1)
        processing_time = round(random.uniform(8.0, 9.5), 1)
        raw_mat_qty_rating = random.randint(1, 5)
        downtime = round(random.uniform(0, 1.5), 1)
        energy_consumption = round(processing_time * random.uniform(15, 20), 1)
        notes = random.choice(['No issues.', 'Standard run.', 'Minor recalibration.', 'All systems nominal.'])
        
        data.append([current_date.strftime('%d/%m/%Y'), material, qty_used, oil_output, processing_time, raw_mat_qty_rating, downtime, energy_consumption, notes])
        
    df = pd.DataFrame(data, columns=['Date', 'Raw Materials', 'Quantity Used(KG)', 'Oil Output(KG)', 'Batch Processing Time(Hours)', 'Raw Materials Quantity(1-5)', 'Machine Downtime(Hours)', 'Energy Consumption(KWH)', 'Notes'])
    return df

# --- 2. Daily Sales Data ---
def generate_sales_data(num_rows):
    data = []
    start_date = date(2025, 1, 1)
    product_types = ['Coconut Oil', 'Palm Oil', 'Sunflower Oil', 'Groundnut Oil']
    payment_methods = ['Card', 'Cash', 'Online']
    
    prev_sales = random.randint(80, 150)
    for i in range(num_rows):
        current_date = start_date + timedelta(days=i)
        product = random.choice(product_types)
        qty_sold = random.randint(80, 150)
        revenue = qty_sold * 100
        payment = random.choice(payment_methods)
        competitor_price = random.randint(80, 110)
        weather = random.randint(20, 30)
        is_festival = 1 if current_date.month == 1 and current_date.day in [1, 26] else 0
        is_school_holiday = 1 if current_date.month in [1, 5] else 0
        
        sales_trend = 'Higher' if qty_sold > prev_sales else ('Lower' if qty_sold < prev_sales else 'Stable')
        prev_sales = qty_sold
        
        data.append([current_date.strftime('%d/%m/%Y'), product, qty_sold, revenue, payment, competitor_price, weather, is_festival, is_school_holiday, sales_trend])
        
    df = pd.DataFrame(data, columns=['Date', 'Product Type', 'Quantity Sold(Liters)', 'Revenue(INR)', 'Payment Method', 'Competitor Price', 'Weather(^C)', 'IsFestival', 'IsSchoolHoliday', 'Sales Trend(Previous Day Sales)'])
    return df

# --- 3. Customer Details Data ---
def generate_customer_data(num_rows):
    data = []
    start_date = date(2025, 1, 1)
    genders = ['M', 'F']
    products = ['Coconut Oil', 'Palm Oil', 'Sunflower Oil', 'Groundnut Oil']
    names = ["Rahul", "Priya", "Amit", "Anjali", "Vikas", "Neha", "Manish", "Deepika", "Rajesh", "Swati"]
    
    for i in range(num_rows):
        customer_id = f'CUST{i+1:03}'
        name = random.choice(names) + ' ' + random.choice(['Sharma', 'Singh', 'Gupta', 'Patel', 'Reddy'])
        contact = f'9{random.randint(100000000, 999999999)}'
        age = random.randint(20, 60)
        gender = random.choice(genders)
        product = random.choice(products)
        qty = random.randint(1, 5)
        purchase_date = start_date + timedelta(days=random.randint(0, 149))
        loyalty = random.choice([0, 1])
        satisfaction = random.randint(3, 5)
        feedback = random.choice(['Great product!', 'Good quality.', 'Satisfied with the purchase.', 'Could be better.'])
        
        data.append([customer_id, name, contact, age, gender, product, qty, purchase_date.strftime('%d/%m/%Y'), loyalty, satisfaction, feedback])
        
    df = pd.DataFrame(data, columns=['Customer ID', 'Name', 'Contact Number', 'Age', 'Gender', 'Product Purchased', 'Quantity(Liters)', 'Date of Purchase', 'Loyalty Program(1/0)', 'Satisfaction Score(1-5)', 'Feedback'])
    return df

# Generate and save the datasets
num_rows = 100
df_production = generate_production_data(num_rows)
df_sales = generate_sales_data(num_rows)
df_customers = generate_customer_data(num_rows)

df_production.to_csv('production_metrics.csv', index=False)
df_sales.to_csv('daily_sales.csv', index=False)
df_customers.to_csv('customer_details.csv', index=False)

print("All three datasets have been generated and saved with the dates in DD/MM/YYYY format.")