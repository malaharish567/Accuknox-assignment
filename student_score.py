from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/students", methods=["GET"])
def get_students():
    data = [
        {"name": "Ram", "score": 75},
        {"name": "Rahul", "score": 78},
        {"name": "Murali", "score": 92},
        {"name": "Aravind", "score": 66},
        {"name": "Vinay", "score": 74},
        {"name": "Harish", "score": 82},
        {"name": "Magesh", "score": 90},
        {"name": "Karthik", "score": 42},
        {"name": "Suresh", "score": 35},
        {"name": "Naveen", "score": 56}
    ]
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)