from fastapi import FastAPI
import joblib
import pandas as pd
import uvicorn
import os

app = FastAPI()
model_path = os.path.join(os.path.dirname(__file__), "..", "models", "delay_model.pkl")
model = None
if os.path.exists(model_path):
    model = joblib.load(model_path)

@app.post('/predict_delay')
def predict(payload: dict):
    if model is None:
        return {'error': 'Model not found. Run models/train_eta.py first.'}
    df = pd.DataFrame([payload])
    prob = float(model.predict_proba(df[['distance_km','ship_hour','ship_dayofweek']])[0,1])
    return {'delay_prob': prob}

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)
