import pandas as pd
import numpy as np
import pickle
import os
from datetime import datetime

# Ensure directories exist
os.makedirs('data', exist_ok=True)
os.makedirs('models', exist_ok=True)

print("🌱 Generating mock data for AgroScope...")

# 1. Generate Mock Crops Dataset
crops_data = {
    'crop_id': range(1, 51),
    'crop_name': np.random.choice(['Wheat', 'Rice', 'Corn', 'Soybean', 'Barley'], 50),
    'optimal_temp': np.random.uniform(15, 35, 50),
    'optimal_humidity': np.random.uniform(40, 80, 50),
    'market_price_per_ton': np.random.uniform(200, 500, 50)
}
df_crops = pd.DataFrame(crops_data)
df_crops.to_csv('crops_master_dataset.csv', index=False)
print("✅ Created crops_master_dataset.csv")

# 2. Generate Mock Farmers Dataset
farmers_data = {
    'farmer_id': range(1, 101),
    'location_lat': np.random.uniform(10, 20, 100),
    'location_lng': np.random.uniform(70, 80, 100),
    'crop_waste_tons': np.random.uniform(1, 50, 100),
    'available_from': [datetime.now().strftime('%Y-%m-%d') for _ in range(100)]
}
df_farmers = pd.DataFrame(farmers_data)
df_farmers.to_csv('farmers_dataset.csv', index=False)
print("✅ Created farmers_dataset.csv")

# 3. Generate Mock Companies Dataset
companies_data = {
    'company_id': range(1, 21),
    'company_name': [f'BioEnergy Co {i}' for i in range(1, 21)],
    'required_crop_type': np.random.choice(['Wheat', 'Rice', 'Corn'], 20),
    'max_price_per_ton': np.random.uniform(250, 550, 20)
}
df_companies = pd.DataFrame(companies_data)
df_companies.to_csv('companies_dataset_expanded.csv', index=False)
print("✅ Created companies_dataset_expanded.csv")

# 4. Create Mock Models (Empty Classes for Logic Checks)
class MockModel:
    def predict(self, X):
        # Return random predictions based on input shape
        return np.random.randint(0, 2, size=len(X))

model = MockModel()

with open('crop_classification_model.pkl', 'wb') as f:
    pickle.dump(model, f)
print("✅ Created crop_classification_model.pkl (Mock)")

with open('matchmaking_model.pkl', 'wb') as f:
    pickle.dump(model, f)
print("✅ Created matchmaking_model.pkl (Mock)")

print("\n🎉 Mock environment ready! You can now run the application.")

