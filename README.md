# 📈 Trading God Bot

A Telegram bot that gives AI-powered trading signals using RSI and GPT-4 explanations.

### 🚀 Features
- Get BUY / SELL / HOLD signals using RSI
- GPT-based simplified reasoning
- Real-time data via Alpha Vantage

### 🛠 Requirements
- Telegram Bot Token
- Alpha Vantage API Key
- OpenAI API Key

### 🔧 Environment Variables

Set these on Render or locally in `.env`:

```
TELEGRAM_BOT_TOKEN=your_token
ALPHA_VANTAGE_API_KEY=your_key
OPENAI_API_KEY=your_key
```

### 📦 Deployment on Render

1. Push this repo to GitHub
2. Go to [https://render.com](https://render.com)
3. Create new Web Service
4. Use:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python bot.py`
5. Add the environment variables
6. Deploy and test on Telegram!

### ✅ Usage
Send:
```
/signal AAPL
```

Bot replies with trading signal and AI explanation.