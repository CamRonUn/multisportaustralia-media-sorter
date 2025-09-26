import scrape
from math import ceil

people = 1490
url = "https://www.multisportaustralia.com.au/races/ironman-703-sunshine-coast-2025"
pages = ceil(people / 50) 

dict = scrape.scrape(url, pages)
scrape.createfolders(dict)
print(dict)


