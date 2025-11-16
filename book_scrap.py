from bs4 import BeautifulSoup
import requests
import json

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

page=1

while True:
    print(f"Scraping page {page}...")
    url=base_url.format(page)
    response=requests.get(url)
    
    soup=BeautifulSoup(response.text,"html.parser")
    
    books=soup.find_all("article",class_="product_pod")
    
    if not books:
        print("Damn bruh 😜 no books")
        break
    
    for book in books:
        title=book.h3.a["title"]
        price=book.find("p",class_="price_color").text
        availability=book.find("p",class_="instock availability").text.strip()
        
        #book page link
        link=book.h3.a["href"]
        link="https://books.toscrape.com/catalogue/"+link
        
        #format data
        
        data={
            "title":title,
            "price":price,
            "availability":availability,
            "link":link
        }
        
        with open("books.jsonl","a",encoding="utf-8") as file:
            file.write(json.dumps(data,ensure_ascii=False)+"\n")
        
        print("✅",title,price,availability,link)
    
    page+=1
    
    
print("Scraping completed.")
        
    