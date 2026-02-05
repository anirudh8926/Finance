import re
import sqlite3
from bs4 import BeautifulSoup   
import urllib.request
import urllib.parse


querysearch  = 'gold price today'
query = urllib.parse.urlencode({'q' : querysearch})
url = f"https://duckduckgo.com/html/?{query}"
requestobject = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
response = urllib.request.urlopen(requestobject)

finalresponse = response.read().decode('utf-8')
response.close()


results = list()
bsobject = BeautifulSoup(finalresponse, "lxml")
x = bsobject("a")
for i in x: 
    results.append(x("b"))
print(results)
    


    
    
    
    
    