import requests
from bs4 import BeautifulSoup
import re
import pandas as pd

urls = [
    "https://www.gnu.org/contact/",
    "https://www.python.org/about/help/",
    "https://www.w3.org/Consortium/contact"
]

data = []

for url in urls:
    try:
        response = requests.get(url)

        soup = BeautifulSoup(response.text, "html.parser")

        text = soup.get_text()

        found_emails = re.findall(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            text
        )

        for email in found_emails:
            data.append([url, email])

        print(f"Completed: {url}")

    except Exception as e:
        print(f"Error in {url}: {e}")

df = pd.DataFrame(data, columns=["Website", "Email"])

df.drop_duplicates(inplace=True)

df.to_csv("emails.csv", index=False)

print("\nEmails Extracted:")
print(df)

print("\nSaved to emails.csv")