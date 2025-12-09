import time
import requests
from pprint import pprint
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By

ZILLOW_ENDPOINT = "https://appbrewery.github.io/Zillow-Clone/"
DOCS_ENDPOINT = "https://docs.google.com/forms/d/e/1FAIpQLSfZabUdQmfZHWaXQaL3_9Ni89KEnq7dMrwwGP21DtvxKWaSOA/viewform?usp=header"

response = requests.get(ZILLOW_ENDPOINT)
data = response.text

soup = BeautifulSoup(data, "html.parser")
price = soup.find_all(name="span", class_="PropertyCardWrapper__StyledPriceLine")
price_list = []
for prices in price:
    raw_price = prices.text
    formatted_price = raw_price[:6]
    price_list.append(formatted_price)

address = soup.select(selector="address")
address_list = []
for addr in address:
    raw_add = addr.text.replace("|", "").strip()
    formatted_add = " ".join(raw_add.replace("|", "").split())
    address_list.append(formatted_add)

link = soup.find_all(name="a", class_="StyledPropertyCardDataArea-anchor")
link_list = []
for link_text in link:
    link_list.append(link_text.get("href"))

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(DOCS_ENDPOINT)

for n in range(len(price_list)):
    time.sleep(3)
    address_input = driver.find_element(By.XPATH,
    value='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
    price_input = driver.find_element(By.XPATH,
    value='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
    link_input = driver.find_element(By.XPATH,
    value='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')

    address_input.send_keys(address_list[n])
    price_input.send_keys(price_list[n])
    link_input.send_keys(link_list[n])

    submit = driver.find_element(By.XPATH, value='//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span')
    submit.click()

    time.sleep(2)
    another_response = driver.find_element(By.XPATH, value='/html/body/div[1]/div[2]/div[1]/div/div[4]/a')
    another_response.click()
