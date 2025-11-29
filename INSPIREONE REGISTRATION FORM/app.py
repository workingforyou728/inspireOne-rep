from flask import Flask, request, jsonify, render_template,redirect,url_for
from flask_cors import CORS
import gspread
from oauth2client.service_account import ServiceAccountCredentials

app = Flask(__name__)
CORS(app)


SHEET_NAME = "inspireOne edu"

def get_sheet():
    scope = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]
    creds = ServiceAccountCredentials.from_json_keyfile_name("service_request.json", scope)
    client = gspread.authorize(creds)
    return client.open(SHEET_NAME).sheet1

@app.route("/")
def form_page():
    return render_template("inspireoneform.html")

@app.route("/submit", methods=["POST"])
def submit():
    try:
        data = request.json
        sheet = get_sheet()

        sheet.append_row([
            data.get("course"),
            data.get("name"),
            data.get("fatherName"),
            data.get("dob"),
            data.get("address"),
            data.get("cell"),
            data.get("qualification")
        ])

        return redirect(url_for("success"))

    except Exception as e:
        print("ERROR:", e)
        return jsonify({"success": False}), 500

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
