from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os

app = Flask(__name__)

# ✅ Configure Gemini API key securely via environment variable
genai.configure(api_key=os.environ.get("GEMINI_API_KEY"))

# ✅ Use the Gemini model (adjust if you use a newer one)
model = genai.GenerativeModel("gemini-2.0-flash")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "")

        if not user_message.strip():
            return jsonify({"reply": "Please enter a message."})

        # Generate response from Gemini
        response = model.generate_content(user_message)
        reply = response.text

        return jsonify({"reply": reply})
    except Exception as e:
        print("Error:", e)
        return jsonify({"reply": "Sorry, something went wrong on the server."}), 500

if __name__ == "__main__":
    # ✅ Render provides PORT automatically
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
