from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello Shiv, from Team A!!!!!!!!!!!!!!!!!!!!!!!!!!1"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
