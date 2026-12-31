from flask import Blueprint, jsonify, request

bp = Blueprint("attendance", __name__)

# Made up for now. The real code will change every 30 seconds.
SESSION_CODE = "482196"

@bp.route("/api/sessions/<int:session_id>/attendance", methods=['POST'])
def register_attendance(session_id):
    # silent=True gives None for a missing or broken body, instead of Flask's own error page
    data = request.get_json(silent=True)
    code = data.get("code") if isinstance(data, dict) else None

    # The wireframe shows the code as "482 196", so ignore spaces
    if not isinstance(code, str) or code.replace(" ", "") != SESSION_CODE:
        return jsonify({"message": "Enter the latest code"}), 400

    message = {
        "session_id": session_id,
        "message": "Attendance Recorded."
    }
    return jsonify(message), 201
