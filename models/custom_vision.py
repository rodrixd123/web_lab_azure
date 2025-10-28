import os
import requests
from dotenv import load_dotenv

load_dotenv()

PREDICTION_URL = os.getenv("PREDICTION_URL")
PREDICTION_KEY = os.getenv("PREDICTION_KEY")

def predict_image(image_bytes):
    """Llama al API de Custom Vision y retorna las predicciones."""
    headers = {
        'Prediction-Key': PREDICTION_KEY,
        'Content-Type': 'application/octet-stream'
    }

    response = requests.post(PREDICTION_URL, headers=headers, data=image_bytes)
    data = response.json()

    if "predictions" not in data:
        return {"tag": "Error", "prob": 0}

    best = max(data['predictions'], key=lambda x: x['probability'])
    return {
        "tag": best['tagName'],
        "prob": round(best['probability'] * 100, 2)
    }
