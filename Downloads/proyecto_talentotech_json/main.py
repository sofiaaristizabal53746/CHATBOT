from flask import Flask, request, jsonify, render_template
from chatbot_logic import procesar_mensaje

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json()
    msg = data.get("message","")
    return jsonify({"response": procesar_mensaje(msg)})

if __name__ == "__main__":
    app.run(debug=True)

    
