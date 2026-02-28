import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# Load the customer details data
df = pd.read_excel('Customer Details Data.xlsx')

# Function to convert mixed dates to datetime
def convert_to_datetime(date):
    if isinstance(date, (int, float)):
        return pd.Timestamp('1899-12-30') + pd.Timedelta(days=date)
    elif isinstance(date, str):
        try:
            return pd.to_datetime(date, format='%m/%d/%Y')
        except ValueError:
            return pd.to_datetime(date)
    else:
        return pd.NaT

# Apply the conversion
df['Date of Purchase'] = df['Date of Purchase'].apply(convert_to_datetime)

# Drop any rows with invalid dates
df = df.dropna(subset=['Date of Purchase'])

# Extract month from date and map to month name
df['Month'] = df['Date of Purchase'].dt.strftime('%b')

# Group by month and sum the quantities for sales volume
monthly_sales = df.groupby('Month')['Quantity (Liters)'].sum().reindex(['Jan', 'Feb', 'Mar', 'Apr', 'May']).fillna(0)

# Plot the line graph
plt.figure(figsize=(10, 6))
plt.plot(monthly_sales.index, monthly_sales.values, marker='o', linestyle='-', color='#ff6666', linewidth=2, markersize=8)
plt.title('Sales Volume (Liters)', color='white', fontsize=14)
plt.xlabel('Months', color='white', fontsize=12)
plt.ylabel('Volume (Liters)', color='white', fontsize=12)
plt.xticks(range(len(monthly_sales.index)), monthly_sales.index, color='white', fontsize=10)
# Convert max value to integer for range, adjust to match image scale if needed, but use data
max_volume = int(max(monthly_sales.values) + 5)
plt.yticks(range(0, max_volume + 1, 5), color='white', fontsize=10)
plt.grid(True, linestyle='-', alpha=0.3, color='gray')  # Light grid to match subtle grid in image
plt.legend(['Sales Volume (Liters)'], loc='lower right', facecolor='black', edgecolor='none', labelcolor='white', marker='o', markersize=6)

# Set dark background
plt.gcf().set_facecolor('black')
plt.gca().set_facecolor('black')

# Adjust layout to prevent label cutoff
plt.tight_layout()

plt.show()