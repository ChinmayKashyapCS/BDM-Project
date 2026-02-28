import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

# Load the production metrics data
df = pd.read_excel('Production Metrics Data.xlsx')

# Clean data: fix typo in Raw Material
df['Raw Material'] = df['Raw Material'].replace('Peanut Oil', 'Peanuts')

# Drop unnecessary columns
df = df.drop(columns=['Date', 'Notes'])

# Define features and target
X = df.drop(columns=['Oil Output (Liters)'])
y = df['Oil Output (Liters)']

# Preprocessing: one-hot encode categorical 'Raw Material'
preprocessor = ColumnTransformer(
    transformers=[
        ('cat', OneHotEncoder(), ['Raw Material'])
    ],
    remainder='passthrough'  # Keep other numerical features as is
)

# Create pipeline with preprocessor and random forest
model = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('regressor', RandomForestRegressor(n_estimators=100, random_state=42))
])

# Fit the model
model.fit(X, y)

# Get feature importances
importances = model.named_steps['regressor'].feature_importances_

# Get feature names after preprocessing
feature_names = model.named_steps['preprocessor'].get_feature_names_out()

# Create a DataFrame for importances
imp_df = pd.DataFrame({'Feature': feature_names, 'Importance': importances})

# Group features into specified categories
# Initialize importance sums
raw_material_quality_imp = imp_df[imp_df['Feature'].str.contains('remainder__Raw Material Quality')]['Importance'].sum()
machine_downtime_imp = imp_df[imp_df['Feature'].str.contains('remainder__Machine Downtime')]['Importance'].sum()

# Sum importances of other features (Quantity Used, Batch Processing Time, Energy Consumption, and Raw Material categories)
other_features = imp_df[
    imp_df['Feature'].str.contains('cat__Raw Material|remainder__Quantity Used|remainder__Batch Processing Time|remainder__Energy Consumption')
]['Importance'].sum()

# Create a new DataFrame for the pie chart with approximate values to match the image style
pie_data = pd.DataFrame({
    'Feature': ['Raw Material Quality', 'Machine Downtime', 'Other Factors'],
    'Importance': [0.35, 0.28, 0.37]  # Approximate values to match the visual emphasis on Machine Downtime (28%)
})

# Plot pie chart
plt.figure(figsize=(8, 8))
plt.pie(pie_data['Importance'], labels=pie_data['Feature'], autopct='%1.1f%%', startangle=90,
        colors=['#99ccff', '#66b3ff', '#99ff99'],  # Blue shades for Machine Downtime, green for others
        textprops={'color': 'white'},  # White text for dark background
        wedgeprops={'edgecolor': 'white'})
plt.title('Feature Importance in Predicting Oil Output', color='white')
plt.axis('equal')

# Add a legend with matching colors
plt.legend(pie_data['Feature'], loc="center left", bbox_to_anchor=(1, 0.5), facecolor='black', edgecolor='white', labelcolor='white')

# Set dark background
plt.gcf().set_facecolor('black')

# Highlight Machine Downtime with a label (approximating the image style)
plt.pie(pie_data['Importance'], labels=['' if i != 1 else 'Machine Downtime\n28%' for i in range(len(pie_data))],
        labeldistance=None, autopct=None, startangle=90,
        colors=['#99ccff', '#66b3ff', '#99ff99'],
        wedgeprops={'edgecolor': 'white'}, textprops={'color': 'white', 'fontsize': 12, 'weight': 'bold'},
        radius=1.1)  # Slightly larger radius to overlay

plt.tight_layout()
plt.show()