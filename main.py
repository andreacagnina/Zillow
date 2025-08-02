from bs4 import BeautifulSoup
import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

Q_URL = 'https://docs.google.com/forms/d/e/1FAIpQLSdnE0AIjG5eUqluod1iveJOcOAE4uWgEX8UvH7lrIzEmvfdwQ/viewform?usp=header'
ZILLOW_URL = 'https://appbrewery.github.io/Zillow-Clone/'

response = requests.get(ZILLOW_URL)
html_content = response.text

soup = BeautifulSoup(html_content, 'html.parser')

links = soup.find_all("a", "property-card-link")
prices = soup.find_all("span", "PropertyCardWrapper__StyledPriceLine")
address = soup.find_all("address")

clean_links=[]
clean_address=[]
clean_prices=[]

for s_adress in address:
    clean_address.append(s_adress.text.replace(" | ", " ").strip())

for price in prices:
    clean_prices.append(price.text.split("/")[0].split("+")[0])

for link in links:
    clean_links.append(link.get('href'))

print(len(clean_links))
print(len(clean_prices))
print(len(clean_address))

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)



for n in range(len(clean_links)):
    driver.get(Q_URL)
    time.sleep(3)

    address=driver.find_element(by=By.XPATH,value='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
    price=driver.find_element(by=By.XPATH, value='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input')
    link=driver.find_element(by=By.XPATH, value='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input')

    submit_button=driver.find_element(by=By.XPATH, value='//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div')

    address.send_keys(clean_address[n])
    price.send_keys(clean_prices[n])
    link.send_keys(clean_links[n])
    submit_button.click()