
import requests

url = "https://zenquotes.io/api/random"

try:
    response = requests.get(url)

    data = response.json()
    with open("QUOTE.txt",'a') as f:
        f.write(f"Quote: {data[0]['q']}\nAuthor: {data[0]['a']}\n\n")

    print("\n Quote:", data[0]["q"])
    print(" Author:", data[0]["a"])

except requests.exceptions.RequestException as e:
    print(" Error:", e)


