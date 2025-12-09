# Stock News Monitor

**Description:**  
This project monitors the daily stock price of a company (Tesla) and retrieves relevant news articles when a significant price change occurs. It demonstrates API usage, data extraction, and automated alerting.

**Technologies Used:**  
- Python  
- Requests  
- NewsAPI  
- Alpha Vantage API  
- SMTP (email notifications)  
- Environment variables (`dotenv`)

**Key Features:**  
- Pulls daily stock prices from Alpha Vantage API.  
- Calculates percentage change in stock price.  
- Retrieves the top 3 news articles from NewsAPI if stock price changes significantly.  
- Sends an email alert summarizing the price change and news headlines.  

**How to Run:**  
1. Clone this repository.  
2. Create a `.env` file with your API keys and email credentials:
    ```
    MY_EMAIL=your_email@example.com
    PASSWORD=your_email_password
    NEWS_API=your_newsapi_key
    STOCK_API=your_alpha_vantage_key
    ```  
3. Run `stock_news_monitor.py`.
