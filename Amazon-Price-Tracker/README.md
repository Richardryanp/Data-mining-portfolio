# Amazon Price Tracker

**Description:**  
This project monitors the price of a specific Amazon product and sends an email alert when the price drops below a certain threshold. It demonstrates web scraping, data extraction, and automation skills.

**Technologies Used:**  
- Python  
- Requests  
- BeautifulSoup  
- SMTP (for email notifications)  
- Environment variables (`dotenv`)

**Key Features:**  
- Scrapes product price from Amazon using BeautifulSoup.  
- Extracts whole and fractional parts of the price to calculate total price.  
- Sends an email alert when the price drops below a threshold.  
- Can be easily extended to track multiple products or log price history.

**How to Run:**  
1. Clone this repository.  
2. Create a `.env` file with your email credentials and user-agent:
    ```
    MY_EMAIL=your_email@example.com
    PASSWORD=your_email_password
    SMTP_ADDRESS=smtp.gmail.com
    User-Agent=your_user_agent_string
    ```  
3. Run `amazon_price_tracker.py`.