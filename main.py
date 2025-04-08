from flask import Flask, request, jsonify
from chatbot import get_response

app = Flask(__name__)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data["message"]
    business_type = data["business_type"]
    response = get_response(user_input, business_type)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
