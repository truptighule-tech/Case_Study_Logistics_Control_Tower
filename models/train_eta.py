# Simple example model training script that reads curated shipments features and trains a dummy model.
import pandas as pd
import os
from sklearn.ensemble import RandomForestClassifier
import joblib

# For demo, create a tiny features file if it doesn't exist
curated_dir = os.path.join(os.path.dirname(__file__), "..", "warehouse", "curated")
os.makedirs(curated_dir, exist_ok=True)
features_path = os.path.join(curated_dir, "shipments_features.parquet")

if not os.path.exists(features_path):
    # create toy features
    import numpy as np
    df = pd.DataFrame({
        'shipment_id': [f'SHP{i:05d}' for i in range(100)],
        'distance_km': np.random.uniform(200, 1200, 100),
        'ship_hour': np.random.randint(0,24,100),
        'ship_dayofweek': np.random.randint(0,7,100),
        'status': np.random.choice(['DELIVERED','DELAYED'], 100, p=[0.9,0.1])
    })
    df.to_parquet(features_path, index=False)

df = pd.read_parquet(features_path)
X = df[['distance_km','ship_hour','ship_dayofweek']].fillna(0)
y = (df['status'] == 'DELAYED').astype(int)

model = RandomForestClassifier(n_estimators=20, random_state=42)
model.fit(X,y)
os.makedirs(os.path.join(os.path.dirname(__file__), "..", "models"), exist_ok=True)
joblib.dump(model, os.path.join(os.path.dirname(__file__), "..", "models", "delay_model.pkl"))
print('Trained demo model and saved to models/delay_model.pkl')
