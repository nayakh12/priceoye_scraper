import requests, pandas as pd
from bs4 import BeautifulSoup




base_url = "https://priceoye.pk/"

categories = ["laptops", 
              "smartwatches",
                "mobiles"]


response = requests.get(base_url)

soup = BeautifulSoup(response.text, "html.parser")

data = []

for category in categories:

    for page in range(1,4):
        if page == 1:
            url = base_url + category
        else:
            url = base_url + category + "?page=" + str(page)

        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        products = soup.find_all("div",class_="productBox")
 

        for product in products:

                title = product.find("h4", class_="p-title")
                price = product.find("div", class_="price-box")
                a_tag = product.find("a")
                if a_tag:
                    link = a_tag["href"]

                if title and price:
                
                    price_text = price.find("span").get_text(strip=True)
                    price_text = price_text.replace("Rs", "").replace(",", "").strip()
                    price_int = int(price_text)

                    data.append([category, 
                                 title.get_text(strip=True), 
                                 price_int, link])

                else:
                    pass
                
df = pd.DataFrame(data , columns=["category","title", "price", "url"] )

df.to_csv("products.csv", index=False)



