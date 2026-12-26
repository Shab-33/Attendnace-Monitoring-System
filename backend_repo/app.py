from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to the Home Page"

@app.route("/returnjson", methods = ['GET'])
def return_json():
    data = {
        "modules": 15,
        "subject": "Data Structures and Algorithms"
    }
    return jsonify(data)



@app.route("/api/sessions/<int:session_id>/attendance", methods=['POST'])
def registerSession(session_id):
    message = {
        "session_id": session_id,
        "message": "Attendance Recorded."       
        }
    return jsonify(message), 201

if __name__ == "__main__":
    app.run(debug=True) 