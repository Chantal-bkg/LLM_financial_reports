from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import tensorflow as tf
import numpy as np
import pickle

app = FastAPI(title="Financial Risk API")

# Chargement du modèle et des outils de prétraitement
model = tf.keras.models.load_model("model.h5")
with open('scaler.pkl', 'rb') as f:
    scaler = pickle.load(f)
with open('encoder.pkl', 'rb') as f:
    encoder = pickle.load(f)

class CompanyData(BaseModel):
    revenue: float
    net_income: float
    total_assets: float
    total_liabilities: float
    cash_flow: float

@app.post("/predict_risk", operation_id="predict_financial_risk")
async def predict_risk(data: CompanyData):
    """Prédit le niveau de risque financier d'une entreprise."""
    try:
        # Préparation des données
        input_list = [[data.revenue, data.net_income, data.total_assets, data.total_liabilities, data.cash_flow]]
        scaled_data = scaler.transform(input_list)
        
        # Prédiction
        prediction = model.predict(scaled_data)
        class_idx = np.argmax(prediction)
        risk_label = encoder.inverse_transform([class_idx])[0]
        confidence = float(np.max(prediction))

        return {
            "risk_level": risk_label,
            "confidence_score": round(confidence, 4),
            "recommendation": "Examen manuel requis" if risk_label == "High" else "Standard"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)
    
    # Dans main.py, modifiez la fin du fichier :
if __name__ == "__main__":
    import uvicorn
    import os
    # Render définit une variable d'environnement PORT
    port = int(os.environ.get("PORT", 8000)) 
    uvicorn.run(app, host="0.0.0.0", port=port)