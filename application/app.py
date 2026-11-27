from flask import Flask, jsonify

app = Flask(__name__)

employees = [
    {"id": 1, "name": "Rahul Sharma", "department": "IT"},
    {"id": 2, "name": "Priya Patil", "department": "HR"},
    {"id": 3, "name": "Amit Shah", "department": "Finance"}
]

@app.route("/")
def home():
    return "Employee Management Application is Running!"

@app.route("/employees")
def get_employees():
    return jsonify(employees)

@app.route("/health")
def health_check():
    return jsonify({
        "status": "healthy",
        "application": "employee-management-app"
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
