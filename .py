from flask import Flask, render_template, request, jsonify
import joblib
import random

app = Flask(__name__)



model = joblib.load("chatbot_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")
label_encoder = joblib.load("label_encoder.pkl")
responses = joblib.load("responses.pkl")




@app.route("/")
def home():
    return render_template("index.html")




@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({
            "response": "Please type something 😊"
        })

    
    X = vectorizer.transform([user_message])

    
    prediction = model.predict(X)[0]

    
    intent = label_encoder.inverse_transform([prediction])[0]

    
    probabilities = model.predict_proba(X)[0]
    confidence = max(probabilities) * 100

    
    if intent in responses:

        possible_responses = responses[intent]

        if isinstance(possible_responses, list):
            bot_response = random.choice(possible_responses)
        else:
            bot_response = possible_responses

    else:
        bot_response = "Sorry, I couldn't understand that 😕"

    return jsonify({
        "response": bot_response,
        "intent": intent,
        "confidence": round(confidence, 2)
    })




if __name__ == "__main__":
    app.run(debug=True)