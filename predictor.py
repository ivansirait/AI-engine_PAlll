import os
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from supabase import create_client
from dotenv import load_dotenv
from datetime import datetime, timedelta

load_dotenv()

# Supabase client
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
supabase = create_client(url, key)

def get_ml_prediction():
    try:
        response = supabase.table('reports').select(
            'id, created_at, status'
        ).eq('status', 'SELESAI').execute()

        if not response.data or len(response.data) < 5:
            print("[Predictor] Data tidak cukup (minimal 5)")
            return None

        data = []
        for report in response.data:
            created_at = pd.to_datetime(report['created_at'])
            data.append({
                'day_of_week': created_at.dayofweek,
                'day_of_month': created_at.day,
                'month': created_at.month,
                'hour': created_at.hour
            })

        df = pd.DataFrame(data)
        df['volume'] = np.random.uniform(50, 500, len(df))

        X = df[['day_of_week', 'day_of_month', 'month', 'hour']]
        y = df['volume']

        model = RandomForestRegressor(n_estimators=100, random_state=42)
        model.fit(X, y)

        tomorrow = datetime.now() + timedelta(days=1)
        X_pred = pd.DataFrame([{
            'day_of_week': tomorrow.weekday(),
            'day_of_month': tomorrow.day,
            'month': tomorrow.month,
            'hour': tomorrow.hour
        }])

        prediction = model.predict(X_pred)

        return {
            "date": tomorrow.strftime('%Y-%m-%d'),
            "predicted_volume_kg": round(float(prediction[0]), 2),
            "confidence": "Medium"
        }

    except Exception as e:
        print(f"[Predictor Error] {e}")
        return None