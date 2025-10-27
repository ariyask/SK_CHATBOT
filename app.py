from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# Replace with your actual Gemini API key
genai.configure(api_key="AIzaSyA9mJOVi6XquxPHm4F9FU_t76wJHeqr8ps")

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

        response = model.generate_content(user_message)
        reply = response.text

        return jsonify({"reply": reply})
    except Exception as e:
        print("Error:", e)
        return jsonify({"reply": "Sorry, something went wrong on the server."}), 500

if __name__ == "__main__":
    app.run(debug=True)
