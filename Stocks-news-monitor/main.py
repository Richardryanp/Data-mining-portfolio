import requests
import smtplib
from email.message import EmailMessage
import os
from dotenv import load_dotenv

load_dotenv()

account_sid = os.environ.get("account_sid")
auth_token = os.environ.get("auth_token")

# Email credentials
MY_EMAIL = os.environ.get("MY_EMAIL")
PASSWORD = os.environ.get("PASSWORD")

# API keys
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"
news_api = os.environ.get("news_api")

STOCK = "TSLA"
COMPANY_NAME = "Tesla Inc"
STOCK_API = os.environ.get("STOCK_API")
STOCK_ENDPOINT = "https://www.alphavantage.co/query"

# Get stock data
parameter = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK,
    "apikey": STOCK_API
}
response = requests.get(STOCK_ENDPOINT, params=parameter)
response.raise_for_status()
data = response.json()["Time Series (Daily)"]
data_list = [value for (key, value) in data.items()]
yesterday_data = data_list[0]
before_yesterday_data = data_list[1]

yesterday_closing_price = float(yesterday_data["4. close"])
before_yesterday_closing_price = float(before_yesterday_data["4. close"])

# Calculate % change
total_percentage = ((yesterday_closing_price - before_yesterday_closing_price) / before_yesterday_closing_price) * 100
stock_percent = abs(round(total_percentage, 2))
tsla_percent = f"🔺{stock_percent}%" if total_percentage > 0 else f"🔻{stock_percent}%"

# Check if threshold is hit
if abs(total_percentage) > 0:
    news_parameter = {
        "qInTitle": COMPANY_NAME,
        "apiKey": news_api,
    }

    news = requests.get(NEWS_ENDPOINT, params=news_parameter)
    news.raise_for_status()
    news_data = news.json()
    articles = news_data["articles"][:3]

    article_list = [
        f"{STOCK}: {tsla_percent}\nHeadline: {article['title']}\nBrief: {article['description']}"
        for article in articles
    ]

    # Send email
    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIL, password=PASSWORD)

        for article in article_list:
            msg = EmailMessage()
            msg["Subject"] = "STOCKS ALERT!"
            msg["From"] = MY_EMAIL
            msg["To"] = MY_EMAIL
            msg.set_content(article)

            connection.send_message(msg)

    print("Email(s) sent successfully.")
else:
    print(f"No major change: {stock_percent}% (<5%) — no email sent.")
