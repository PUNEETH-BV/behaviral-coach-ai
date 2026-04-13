"""
Behavioral Coach — Core Logic
Sentiment scoring, panic-sell detection, and coaching-message generation.
"""

import random

# ---- Panic-Trigger Keywords ----
PANIC_KEYWORDS = [
    "crash", "crashing", "panic", "scared", "fear", "worried", "dump",
    "blood", "red", "collapse", "recession", "war", "scam", "fraud",
    "loss", "losing", "tanking", "plummeting", "falling", "dropping",
]

# ---- Coaching Templates ----
COACHING_CALM = [
    "📊 Markets have recovered from every single crash in history. The Sensex fell 38%% in March 2020 — and hit all-time highs within 18 months.",
    "🧘 Take a breath. Studies show that investors who check their portfolio <1x/month outperform daily checkers by 2–3%% annually.",
    "💡 Remember: you bought {ticker} for a reason. Has the fundamental thesis changed, or just the price?",
    "📈 India's GDP is projected to grow 6.5%% in FY26. Short-term volatility doesn't erase long-term structural growth.",
    "🛡️ Warren Buffett's rule #1: Never lose money. Rule #2: Never forget rule #1. But he means *permanent* loss — not a temporary dip.",
]

COACHING_HOLD = [
    "⏳ You've only held {ticker} for {days} days. Give your investment thesis at least 6–12 months to play out.",
    "📉 A {loss}%% dip feels painful, but historically, staying invested through 10%% corrections yields positive returns >85%% of the time within 12 months.",
    "🔍 Before selling, ask: Would I buy {ticker} at today's price? If yes, selling makes no sense.",
]

COACHING_OK = [
    "✅ Your decision looks well-reasoned. No signs of emotional bias detected.",
    "👍 This trade appears rational. Keep maintaining your disciplined approach!",
    "🎯 Good discipline! Data-driven decisions like this are what separate successful investors.",
]


def _sentiment_score(reason: str) -> float:
    """
    Score the emotional content of a trading reason.
    Returns 0.0 (fully rational) to 1.0 (fully emotional/panic).
    """
    if not reason:
        return 0.3  # no reason given — mild concern
    words = reason.lower().split()
    panic_count = sum(1 for w in words if any(kw in w for kw in PANIC_KEYWORDS))
    score = min(panic_count / max(len(words), 1) * 3, 1.0)
    return round(score, 2)


def _holding_risk(holding_days: int) -> str:
    """Classify risk based on how long the asset was held."""
    if holding_days < 7:
        return "high"
    elif holding_days < 30:
        return "medium"
    elif holding_days < 180:
        return "low"
    return "very_low"


def analyze_trade(
    action: str,
    ticker: str,
    reason: str,
    holding_days: int,
    loss_pct: float,
) -> dict:
    """
    Analyze a single trade for emotional bias.
    Returns a dict with sentiment, risk signals, and overall bias level.
    """
    sentiment = _sentiment_score(reason)
    hold_risk = _holding_risk(holding_days)

    signals = []
    if action.lower() == "sell" and sentiment > 0.5:
        signals.append("panic_language_detected")
    if action.lower() == "sell" and holding_days < 7:
        signals.append("very_short_holding_period")
    if loss_pct < -10:
        signals.append("large_unrealized_loss")
    if loss_pct < -5 and holding_days < 14:
        signals.append("early_loss_aversion")

    # Overall bias level
    if len(signals) >= 3:
        bias = "critical"
    elif len(signals) >= 2:
        bias = "high"
    elif len(signals) >= 1:
        bias = "moderate"
    else:
        bias = "low"

    return {
        "ticker": ticker.upper(),
        "action": action.lower(),
        "sentiment_score": sentiment,
        "holding_risk": hold_risk,
        "risk_signals": signals,
        "bias_level": bias,
        "holding_days": holding_days,
        "loss_pct": loss_pct,
    }


def generate_coaching(analysis: dict) -> str:
    """Generate a coaching message based on the trade analysis."""
    bias = analysis["bias_level"]
    ticker = analysis["ticker"]
    days = analysis["holding_days"]
    loss = abs(analysis["loss_pct"])

    if bias in ("critical", "high"):
        pool = COACHING_CALM + COACHING_HOLD
    elif bias == "moderate":
        pool = COACHING_HOLD
    else:
        pool = COACHING_OK

    msg = random.choice(pool)
    msg = msg.replace("{ticker}", ticker)
    msg = msg.replace("{days}", str(days))
    msg = msg.replace("{loss}", f"{loss:.1f}")
    return msg
