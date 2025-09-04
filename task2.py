
import requests
from bs4 import BeautifulSoup

print("Basic Web Vulnerability Scanner")

url = input("Enter website (with http/https): ")

sql_payload = "' OR '1'='1"
xss_payload = "<script>alert(1)</script>"

try:
    page = requests.get(url)
except requests.exceptions.RequestException as e:
    print("Error fetching website:", e)
    exit()

soup = BeautifulSoup(page.text, "html.parser")

forms = soup.find_all("form")
num_forms = len(forms)
print("Number of forms found:", num_forms)

if num_forms == 0:
    print("No forms found")
for i, form in enumerate(forms, start=1):
    print(f"\nChecking form {i}...")
    if sql_payload in page.text:
        print("Possible SQL Injection issue")
    if xss_payload in page.text:
        print("Possible XSS issue")
