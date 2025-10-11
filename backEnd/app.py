from flask import Flask, request, jsonify
from flask_cors import CORS
from generateJson import generateJsonFn
from summarizer import summarizeJson
from localApiCall import callLocalApi
app = Flask(__name__)
CORS(app)  # allow requests from React

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "")
    jsonData = generateJsonFn(question)
    # things to do : now will connect it to amp api to get the response of the template tables
    #resultLocalApi = callLocalApi(jsonData)
    summarizeAnswer = summarizeJson(question, jsonData["result"]["item"])

    return jsonify({"answer": summarizeAnswer})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
