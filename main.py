from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import tensorflow as tf
import numpy as np
import pickle
import os

app = FastAPI(title="Financial Risk API")

# Chargement sécurisé des modèles
model = tf.keras.models.load_model("model.h5")
scaler = pickle.load(open('scaler.pkl', 'rb'))
encoder = pickle.load(open('encoder.pkl', 'rb'))

# 1. Aligner les champs sur le CSV (6 colonnes)
class SportData(BaseModel):
    football: float
    mens_basketball: float
    womens_basketball: float
    other_sports: float
    non_program_specific: float
    total: float

@app.post("/predict_risk")
async def predict_risk(data: SportData):
    try:
        # 2. Préparation des données avec les 6 colonnes attendues
        input_list = [[
            data.football, 
            data.mens_basketball, 
            data.womens_basketball, 
            data.other_sports, 
            data.non_program_specific, 
            data.total
        ]]
        
        # Le scaler attend 6 colonnes, il les recevra ici
        scaled_data = scaler.transform(input_list)
        
        # Prédiction
        prediction = model.predict(scaled_data)
        class_idx = np.argmax(prediction)
        risk_label = str(encoder.inverse_transform([class_idx])[0])
        confidence = float(np.max(prediction))

        return {
            "prediction_category": risk_label,
            "confidence_score": round(confidence, 4)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000)) 
    uvicorn.run(app, host="0.0.0.0", port=port)