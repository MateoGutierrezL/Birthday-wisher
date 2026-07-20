##################### Extra Hard Starting Project ######################
import datetime as dt
import random
import smtplib
import pandas
import os

# 1. Update the birthdays.csv
data = pandas.read_csv("birthdays.csv")
data_dict = data.to_dict(orient="records")

# 2. Check if today matches a birthday in the birthdays.csv
today = dt.datetime.now()
today_month = today.month
today_day = today.day

def send_email(emailaddrs, msg):

    email = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASS")

    if not email or not password:
        raise ValueError("Error: EMAIL_USER o EMAIL_PASS no están configuradas.")

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user= email, password=password)
        connection.sendmail(
            from_addr=email,
            to_addrs=emailaddrs,
            msg=f"Subject: Happy birthday!!\n\n{msg}"
        )

for person in data_dict:
    if person["month"] == today_month and person["day"] == today_day:
        
        letters = ["letter_templates/letter_1.txt", "letter_templates/letter_2.txt", "letter_templates/letter_3.txt"]
        letter = random.choice(letters)

        with open(letter, "r") as letter_file:
            content = letter_file.read()

        card = content.replace("[NAME]", person["name"])
        
        send_email(person["email"], card)





