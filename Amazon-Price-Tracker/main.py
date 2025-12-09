import requests
from bs4 import BeautifulSoup
from pprint import pprint
import smtplib
from dotenv import load_dotenv, find_dotenv
import os

load_dotenv()

MY_EMAIl = os.environ.get("MY_EMAIL")
PASSWORD = os.environ.get("PASSWORD")
SMTP_ADDRESS = os.environ.get("SMTP_ADDRESS")
USER_AGENT = os.environ.get("User-Agent")

# AMAZON_ENDPOINT = ("https://www.amazon.com/SAMSUNG-27-Inch-Odyssey-FreeSync-LS27CG552ENXZA/dp/B0CQRYS74G"
#                    "/ref=sr_1_3?crid=3CH86MW0HSALG&dib=eyJ2IjoiMSJ9.Z1Deef3wQ3M_I633NsaRiZzopccrAjsAyQCZ"
#                    "XgitXay5WuUSrpgOhpBJTSGMG-KhFDJn1w9DaF9Me7PW9x4kDtX-XzNbDlRHwRLZnv6YtlSbbQzioVNdATRZ"
#                    "fi4jwQJnB0Otc_yLR82CBCx63aAEdOfzkvt6IpC6aiMOdsR5R_pF_hRdtDwu2-nJd7hB1xpYDLRRwSd5t4T6u"
#                    "vz5dsSf1oK-wXcPKCxNrB27glhJ0hc.Qi987m7qZwjBj2cl19afKxOr0-Dfrxe2SpRHcEWcLYM&dib_tag=se"
#                    "&keywords=samsung%2Bodyssey%2Bmonitor%2B27%2Binch&qid=1753887051&sprefix=monitor%2B"
#                    "samsung%2B27%2Bod%2Caps%2C383&sr=8-3&th=1")

AMAZON_ENDPOINT = "https://www.amazon.com/dp/B075CYMYK6?ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6&th=1"

header = {
    "User-Agent": USER_AGENT,
    "Accept-Language":"en-US,en;q=0.9,id;q=0.8"
}

response = requests.get(url=AMAZON_ENDPOINT, headers=header)
data = response.text

soup = BeautifulSoup(data, "html.parser")
main_price = soup.find(name="span", class_="a-price-whole").get_text()
commas_price = soup.find(name="span", class_="a-price-fraction").get_text()

total_price = float(main_price + commas_price)

product_text = soup.find(name="h1", id="title",
                         class_="a-size-large a-spacing-none").get_text()
print(product_text)

#INSTANT POT PRODUCT
if total_price < 100:
    with smtplib.SMTP(host=SMTP_ADDRESS, port=587) as connection:
        connection.starttls()
        connection.login(user=MY_EMAIl, password=PASSWORD)
        connection.sendmail(from_addr=MY_EMAIl,
                            to_addrs=MY_EMAIl,
                            msg=f"Subject: 🚨🚨🚨 Amazon Price Alert 🚨🚨🚨\n\n"
                                f"{product_text}\n{AMAZON_ENDPOINT}".encode("utf-8"))

#SAMSUNG MONITOR
# if total_price < 150:
#     with smtplib.SMTP(host=SMTP_ADDRESS, port=587) as connection:
#         connection.starttls()
#         connection.login(user=MY_EMAIl, password=PASSWORD)
#         connection.sendmail(from_addr=MY_EMAIl,
#                             to_addrs=MY_EMAIl,
#                             msg=f"Subject: 🚨🚨🚨 Amazon Price Alert 🚨🚨🚨\n\n"
#                                 f"{product_text}\n{AMAZON_ENDPOINT}".encode("utf-8"))