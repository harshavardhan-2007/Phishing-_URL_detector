import re
import validators
url=input("Enter URL : ")
score=0
if validators.url(url):
    print("Valid URL")
else:
    print("Invalid URL")
    exit()
if "https://" not in url:
    print("No https detected")
    score+=1
if len(url)>50:
    print("URL is too long")
    score+=1
if "@" in url:
    print("@ Symbol Detected")
ip_pattern=r"(\d{1,3}\.){3}\d{1,3}"
if re.search(ip_pattern,url):
    print("IP address detected in URL")
    score+=1
keywords=["login","verify","bank","secure","update"]
for words in keywords:
    if words in url.lower():
        print(f"Suspecious keyword detected {words}")
        score+=1
print("\n RESULT\n")
if score>=3:
    print("Possible Phishing URL")
else:
    print("Looks Safe")
