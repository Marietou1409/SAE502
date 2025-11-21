from flask import Flask
import requests

app = Flask(__name__)

WEB_URL = "http://web:80"

@app.route("/")
def check_web():
    try:
        r = requests.get(WEB_URL, timeout=2)
        if r.status_code == 200:
            return "STATUS: OK - Web server reachable\n"
        else:
            return f"STATUS: ERROR - HTTP {r.status_code}\n"
    except Exception as e:
        return f"STATUS: ERROR - {e}\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
