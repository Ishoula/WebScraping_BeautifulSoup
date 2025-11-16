from bs4 import BeautifulSoup
import requests
import csv
import json

# url="https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
}

# response=requests.get(url,headers=HEADERS)
# soup=BeautifulSoup(response.text,"html.parser")

# table=soup.find("table",class_="wikitable")
# rows=table.find_all("tr")

# with open("countries_population.csv","a",newline="",encoding="utf-8") as file:
#     writer=csv.writer(file)
    
#     for row in rows:
#         cols=[td.get_text(strip=True) for td in row.find_all(["th","td"])]
#         writer.writerow(cols)
        
# print("Saved countries population data to countries_population.csv")

#Scrapping a profile


elon_url="https://en.wikipedia.org/wiki/Elon_Musk"
elon_response=requests.get(elon_url,headers=HEADERS)
soup=BeautifulSoup(elon_response.text,"html.parser")

infobox=soup.find("table",class_="infobox")
data={}

for row in infobox.find_all("tr"):
    header=row.find("th")
    value=row.find("td")
    if header and value:
        data[header.get_text(strip=True)]=value.get_text(" ",strip=True)
        
    with open("elon_musk.json","w",encoding="utf-8") as file:
        json.dump(data,file,ensure_ascii=False,indent=4)
        
print("Saved Elon Musk profile data to elon_musk.json")