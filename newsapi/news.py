import requests 
query = "data science"
api = "7ed4a7b323e74da7a0a1c1b63d0baf31"
url = f"https://newsapi.org/v2/everything?q={query}&from=2025-09-25&sortBy=publishedAt&apiKey={api}"
print(url)
r = requests.get(url)
data = r.json()
articles = data["articles"]
for article in articles:
    print(article["title"],article["url"])
    print("\n********\n")