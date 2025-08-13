import requests

product_id = input("Enter Urun ID: ")

url = f"https://dummyjson.com/products/{product_id}"
response = requests.get(url)
data = response.json()


def product_info():
    print("===== PRODUCT INFO =====")
    print(f"Name: {data['title']}")
    print(f"Description: {data['description']}")
    print(f"Category: {data['category']}")
    print(f"Price: {data['price']}")
    print(f"Stock: {data['stock']}")
    print(f"Brand: {data['brand']}")

if response.status_code == 200:
    product_info()
else:
    print("Something went wrong")