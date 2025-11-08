from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)

@app.route("/api/convert", methods=["POST"])
def api_convert():
    data = request.get_json()
    usd = float(data.get("usd", 0))

    url = "https://api.exchangerate-api.com/v4/latest/USD"
    rate = requests.get(url).json()["rates"]["INR"]
    inr = round(usd * rate, 2)

    return {"usd": usd, "inr": inr, "rate": rate}


if __name__ == '__main__':

    app.run(host="0.0.0.0", port=5000, debug=True)
