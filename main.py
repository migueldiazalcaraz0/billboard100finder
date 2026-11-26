import requests
from bs4 import BeautifulSoup

response = requests.get("https://appbrewery.github.io/bakeboard-hot-100/2003-03-08/")

top_100 = response.text

songs = []

rank = []


soup = BeautifulSoup(top_100,"html.parser")


print(soup)