from flask import Flask, jsonify, request

app = Flask(__name__)

# -------------------------
# HOME ROUTE
# -------------------------
@app.route('/')
def home():
    return jsonify({
        "message": "Welcome to the Home Page",
        "status": "OK"
    })

# -------------------------
# ABOUT ROUTE
# -------------------------
@app.route('/about')
def about():
    return jsonify({
        "message": "This is the About Page",
        "description": "This API is created using Python Flask."
    })

# -------------------------
# SERVICES ROUTE
# -------------------------
@app.route('/services')
def services():
    service_list = [
        "Web Development",
        "Mobile App Development",
        "AI/ML Solutions",
        "Cloud Services"
    ]
    return jsonify({
        "message": "Our Services",
        "services": service_list
    })

# -------------------------
# CONTACT ROUTE (GET + POST)
# -------------------------
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'GET':
        return jsonify({
            "message": "Contact Page",
            "info": "Send POST request with name and message"
        })
    elif request.method == 'POST':
        data = request.get_json()
        name = data.get("name")
        message = data.get("message")
        
        return jsonify({
            "status": "Received",
            "name": name,
            "message": message
        })

# -------------------------
# MAIN
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)
