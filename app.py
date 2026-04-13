"""
Behavioral Coach AI — Flask Application
Endpoints for analyzing trades and generating coaching messages.
"""

from flask import Flask, render_template, request, jsonify
from coach import analyze_trade, generate_coaching

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    """
    Analyze a trade action for emotional bias.
    Expects JSON: { "action": "sell", "ticker": "RELIANCE", "reason": "market is crashing",
                    "holding_days": 5, "loss_pct": -8.2 }
    """
    data = request.get_json(force=True)
    result = analyze_trade(
        action=data.get("action", "sell"),
        ticker=data.get("ticker", "UNKNOWN"),
        reason=data.get("reason", ""),
        holding_days=data.get("holding_days", 0),
        loss_pct=data.get("loss_pct", 0.0),
    )
    return jsonify(result)


@app.route("/coach", methods=["POST"])
def coach():
    """
    Generate a personalized coaching message.
    Expects JSON: { "action": "sell", "ticker": "TCS", "reason": "panic",
                    "holding_days": 3, "loss_pct": -12.5 }
    """
    data = request.get_json(force=True)
    analysis = analyze_trade(
        action=data.get("action", "sell"),
        ticker=data.get("ticker", "UNKNOWN"),
        reason=data.get("reason", ""),
        holding_days=data.get("holding_days", 0),
        loss_pct=data.get("loss_pct", 0.0),
    )
    message = generate_coaching(analysis)
    return jsonify({"analysis": analysis, "coaching": message})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
