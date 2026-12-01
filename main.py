import requests
from bs4 import BeautifulSoup
from ytmusicapi import YTMusic



response = requests.get("https://appbrewery.github.io/bakeboard-hot-100/2003-03-08/")

top_100 = response.text

songs = []

rank = []

video_ids = []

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

## Start yt api
yt = YTMusic("browser.json")



## Song ID Grabbing 

def get_video_ids(query):
    results = yt.search(query,filter="songs",limit=1)
    if results:
        return results[0]["videoId"]
    return None
for s in songs:
    vid = get_video_ids(s)
    if vid:
        video_ids.append(vid)
    else:
        print(f"Unable to locate{s}")




playlist = yt.get_library_playlists()

# Create Playlist and check for Duplicates correctd

titles = [p["title"] for p in playlist]
if playlist_title in titles:
    print("Playlist already exist change title")
else:
    new_playlist = yt.create_playlist(title=playlist_title, description="Python project", privacy_status="Public",video_ids=video_ids)
        






