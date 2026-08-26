from flask import Flask, jsonify
import random
import time
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
@app.after_request
def add_cors_headers(response):
    response.headers["Access-Control-Allow-Origin"] = "*"
    return response

def generate_sensor_data():
    rainfall = random.randint(0, 120)
    water_level = random.randint(10, 100)
    humidity = random.randint(40, 100)
    temperature = random.randint(20, 40)

    # Calculate flood risk
    risk_score = (
        rainfall * 0.4 +
        water_level * 0.5 +
        humidity * 0.1
    )

    if risk_score >= 75:
        risk = "CRITICAL"
    elif risk_score >= 50:
        risk = "HIGH"
    elif risk_score >= 30:
        risk = "MODERATE"
    else:
        risk = "LOW"

    return {
        "rainfall": rainfall,
        "water_level": water_level,
        "humidity": humidity,
        "temperature": temperature,
        "risk_score": round(risk_score, 2),
        "risk": risk,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }


@app.route("/data")
def get_data():
    return jsonify(generate_sensor_data())


@app.route("/")
def home():
    return "Real-Time Flood Monitoring Server is Running!"


if __name__ == "__main__":
    app.run(debug=True)