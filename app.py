from flask import Flask, render_template, request, jsonify

from gemini_ai import ask_gemini

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat")
def chat():
    return render_template("chat.html")


@app.route("/chat_api", methods=["POST"])
def chat_api():

    user_message = request.json.get("message")

    try:

        reply = ask_gemini(user_message)

        return jsonify({
            "response": reply
        })

    except Exception as e:

        return jsonify({
            "response": str(e)
        }),500


if __name__=="__main__":
    app.run(debug=True)