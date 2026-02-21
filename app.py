from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "Bienvenue sur mon API"

@app.route("/health")
def health_check():
    return "OK"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
