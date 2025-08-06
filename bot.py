import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
from config import TELEGRAM_BOT_TOKEN
from ml_engine import get_trading_signal
from explain import get_gpt_explanation

async def signal(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) == 0:
        await update.message.reply_text("Please provide a stock symbol like: /signal AAPL")
        return

    symbol = context.args[0].upper()
    signal_result = get_trading_signal(symbol)
    explanation = get_gpt_explanation(symbol, signal_result)

    reply = f"📈 Signal for {symbol}:

🔹 Action: {signal_result}

🧠 AI Insight:
{explanation}"
    await update.message.reply_text(reply)

app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
app.add_handler(CommandHandler("signal", signal))
app.run_polling()