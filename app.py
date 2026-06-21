import smtplib  # This fixes the Pylance/undefined error
import csv
import requests
from bs4 import BeautifulSoup
import datetime
import time
import pandas as pd
import smtplib
from email.message import EmailMessage


# URL = 'https://www.amazon.in/Allen-Solly-Regular-AMKP317G04249_Jet-Black_Large/dp/B06Y2FG6R7/ref=sr_1_6?crid=213QIKE80TYRM&dib=eyJ2IjoiMSJ9.l1QQJ7adW2UdhbYKvUNxgZUmVgVvMTPcXMUDKfO0gKGtrxAiyXz9X3bZVjgOj5w_m3OEqEQ9lqoK39hd0soJN-yQBia2CXPccE_hwb0s3AXdA9rWHYOD_rk-zF7Zn6Bt58SSHTOfJw7IYL-GvvVPzlhcx1Fw9JaZ0e4qwWU08RhxcPGwf_oZBHlkvoK78u0hCK4zdcCtaLZqZEtv59_oyUwR5eBJKD0JX_KBDHCbw4CCl33diyBM2i42eoMOKV_IDdpMGOTl9riWX-ojx3uPnelBlsTlCuDbGoPlYzlMomU.rfSRYu6xicFJVgC5bmliFncxLx5t8FrtyqGG2wXA2Y8&dib_tag=se&keywords=t%2Bshirt%2Bfor%2Bman&qid=1781273979&sprefix=t%2Bshiry%2Caps%2C443&sr=8-6&th=1&psc=1'
# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36",
#     "Accept-Encoding": "gzip, deflate",
#     "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
#     "DNT": "1",
#     "Connection": "close",
#     "Upgrade-Insecure-Requests": "1"
# }

# page = requests.get(URL, headers=headers)
# # Parse once, skip the redundant .prettify() parsing step
# soup = BeautifulSoup(page.content, "html.parser")

# # Extract the Title
# title_element = soup.find('span', id='productTitle')
# title = title_element.get_text().strip() if title_element else "No Title Found"

# # Extract the Price using a more robust selector
# price_element = soup.find('span', class_='a-price-whole')

# if price_element:
#     # Amazon prices often have a trailing dot (e.g., "599."), replace/strip it
#     price = price_element.get_text().replace('.', '').strip()
# else:
#     price = "Price Not Available"

# print("Product Title:", title)
# print("Product Price (Cleaned):", price)

# import datetime
# today = datetime.date.today()

# print(today)

# # Create CSV and write headers and data into the file
# header = ['Title', 'Price', 'Date']
# data = [title, price, today]

# with open('AmazonWebScraperDataset.csv', 'w', newline='', encoding='UTF8') as f:
#     writer = csv.writer(f)
#     writer.writerow(header)
#     writer.writerow(data)


# df = pd.read_csv(
#     r'C:\Users\USER\Desktop\Amazon Web Scraper Project\AmazonWebScraperDataset.csv')

# print(df)

# #Now we are appending data to the csv

# with open('AmazonWebScraperDataset.csv', 'a+', newline='', encoding='UTF8') as f:
#     writer = csv.writer(f)
#     writer.writerow(data)

# Combine all of the above code into one function
def check_price():
    URL = 'https://www.amazon.in/Allen-Solly-Regular-AMKP317G04249_Jet-Black_Large/dp/B06Y2FG6R7/ref=sr_1_6'

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36",
        "Accept-Encoding": "gzip, deflate",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "DNT": "1",
        "Connection": "close",
        "Upgrade-Insecure-Requests": "1"
    }

    page = requests.get(URL, headers=headers)
    soup = BeautifulSoup(page.content, "html.parser")

    # Extract the Title
    title_element = soup.find('span', id='productTitle')
    title = title_element.get_text().strip() if title_element else "No Title Found"

    # Extract the Price
    price_element = soup.find('span', class_='a-price-whole')
    if price_element:
        price = price_element.get_text().replace('.', '').strip()
    else:
        price = "Price Not Available"

    today = datetime.date.today()
    data = [title, price, today]

    # FIX: Indented writer.writerow so it runs BEFORE the file closes
    with open('AmazonWebScraperDataset.csv', 'a+', newline='', encoding='UTF8') as f:
        writer = csv.writer(f)
        writer.writerow(data)


# Infinite loop to scrape
while True:
    check_price()
    time.sleep(86400)


def send_mail():
    server = smtplib.SMTP_SSL('smtp.gmail.com', 465)
    server.ehlo()
    server.ehlo()

    # Replace 'xxxxxxxxxxxxxx' with your generated 16-digit Google App Password
    server.login('gargpakhi09@gmail.com', 'xxxxxxxxxxxxxx')

    subject = "The Shirt you want is below $15! Now is your chance to buy!"
    body = "Alex, This is the moment we have been waiting for. Now is your chance to pick up the shirt of your dreams. Don't mess it up! Link here: https://www.amazon.com/Funny-Data-Systems-Business-Analyst/dp/B07FNW9FGJ/ref=sr_1_3?dchild=1&keywords=data+analyst+tshirt&qid=1626655184&sr=8-3"

    msg = f"Subject: {subject}\n\n{body}"

    # server.sendmail requires: sender, recipient, message
    server.sendmail(
        'gargpakhi09@gmail.com',  # From
        'gargpakhi09@gmail.com',  # To (replace with your recipient's email)
        msg
    )
    server.quit()  # Always quit the server to end the session


if price < 14:
    send_mail()
