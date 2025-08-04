from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the API Call Generator!"

@app.route('/generate_api_call', methods=['POST'])
def generate_api_call():
    data = request.get_json()
    # Example: return dummy API call for now
    return jsonify({
        "method": "GET",
        "url": "https://api.example.com/data",
        "headers": {"Authorization": "Bearer <token>"},
        "body": None
    })

if __name__ == '__main__':
    app.run(debug=True)
