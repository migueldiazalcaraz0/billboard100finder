import requests
from bs4 import BeautifulSoup

response = requests.get("https://appbrewery.github.io/bakeboard-hot-100/2003-03-08/")

top_100 = response.text

songs = []

rank = []


artist = []


soup = BeautifulSoup(top_100,"html.parser")

num_soup = soup.find_all("span",class_="chart-entry__rank-number")
# num = num_soup.get_text()
name = soup.find_all("span",class_="chart-entry__artist")

song = soup.find_all("h3",class_="chart-entry__title")


for num in num_soup:
    current = num.get_text()
    rank.append(current)


for n in name:
    current = n.get_text()
    artist.append(current)


for s in song:
    current = s.get_text()
    songs.append(current)

print(rank)
print(artist)
print(songs)