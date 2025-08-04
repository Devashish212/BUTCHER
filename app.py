from flask import Flask, request, jsonify
import joblib
import pandas as pd

app = Flask(_name_)

# Load the trained model
model = joblib.load("model/co2_model.pkl")

@app.route('/')
def home():
    return "CO₂ Prediction API is running!"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        # Extract features
        make = int(data['Make_num'])  # encoded number (like 1, 2, 3...)
        engine_size = float(data['Engine_Size_L'])

        # Convert to DataFrame
        input_data = pd.DataFrame([[make, engine_size]], columns=['Make_num', 'Engine Size(L)'])

        # Make prediction
        prediction = model.predict(input_data)[0][0]

        return jsonify({
            'predicted_co2_emission': round(prediction, 2)
        })

    except Exception as e:
        return jsonify({'error': str(e)})

if _name_ == '_main_':
    app.run(debug=True)
