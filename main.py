import requests
from bs4 import BeautifulSoup
from ytmusicapi import YTMusic



response = requests.get("https://appbrewery.github.io/bakeboard-hot-100/2003-03-08/")

top_100 = response.text

songs = []

rank = []

playlist_title = "Billboard 100"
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

# print(rank)
# print(artist)
# print(songs)
## Get Playlist areaa
yt = YTMusic("browser.json")

# playlist = yt.get_library_playlists()

# print(playlist)
## Create Playlist and check for Duplicates
# for p in playlist:
#     if p["title"] == playlist_title:
#         print("Change title")
#     else:
#         new_playlist = yt.create_playlist(title="billboard_100", description="Python project", privacy_status="Public",video_ids=songs)



print(songs)


