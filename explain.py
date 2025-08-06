import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def get_gpt_explanation(symbol, signal):
    prompt = f"Explain in simple terms what the trading signal '{signal}' means for the stock {symbol}."
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"(AI error: {e})"