# 🧠 Behavioral Coach AI

> **AI-powered coaching to combat panic selling and emotional bias in investing**

98% of younger Indian investors report positive experiences with AI, yet many still fall into the "panic selling" cycle during market volatility. This project builds an AI behavioral coach that analyzes trading patterns and delivers calm, data-driven coaching.

## Features

- 📊 **Sentiment Scoring** — Analyzes the emotional tone of your trading actions
- 📉 **Volatility Context** — Compares your sell decisions against actual market conditions
- 💬 **Coaching Messages** — Personalized, research-backed guidance to reduce bias
- 🚦 **Risk Signal Detection** — Flags panic-selling patterns in real-time
- 🌙 **Premium Dark UI** — Clean web interface for interaction

## Quick Start

```bash
pip install -r requirements.txt
python app.py
```

Visit `http://localhost:5000` in your browser.

## API Endpoints

| Endpoint      | Method | Description                           |
|---------------|--------|---------------------------------------|
| `/`           | GET    | Web UI for coaching interaction       |
| `/analyze`    | POST   | Analyze a trade action for bias       |
| `/coach`      | POST   | Get personalized coaching message     |

## Part of [usemoney.ai](https://usemoney.ai)
