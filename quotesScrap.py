from bs4 import BeautifulSoup
import requests
import json
url="https://quotes.toscrape.com/"
response=requests.get(url)
html_content=response.text
print(html_content[:500])
soup=BeautifulSoup(html_content,'html.parser')
print(soup.prettify()[:500])
quotes=soup.find_all('span',class_='text')
authors=soup.find_all('small',class_='author')
links=soup.find_all("a")
for quote,author in zip(quotes,authors):
    print(f"{quote.text}-{author.text}")
    
    
print("Links on the page:")
for link in links:
    link_href=link.get("href")
    print(link_href)
    
    
# handle Pagination
page=1
while True:
    url=f"https://quotes.toscrape.com/page/{page}/"
    response=requests.get(url)
    soup = BeautifulSoup(response.text,"html.parser")
    quotes=soup.find_all('span',class_='text')
    authors=soup.find_all('small',class_='author')

   
    if not quotes:
        break
    for quote,author in zip(quotes,authors):
        data=[{'quote':quote.text, "author":author.text}]
        with open("quotes.jsonl",'a',encoding="utf-8") as file:
            json.dump(data,file,ensure_ascii=False,indent=4)
        
        print(quote.text)
        
        
    page+=1
    
#saving the data
