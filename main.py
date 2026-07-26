from bs4 import BeautifulSoup
import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv
from pprint import pprint
import os

load_dotenv()
URL = "https://appbrewery.github.io/bakeboard-hot-100/"
scope = "playlist-modify-private"
date = input("Enter the date you wanna travel to (in the format of yyyy-mm-dd): ")
year = date.split('-')[0]
spotipy_client_id = os.getenv("SPOTIPY_CLIENT_ID")
spotipy_client_secret = os.getenv("SPOTIPY_CLIENT_SECRET")
spotipy_redirect_url = os.getenv("SPOTIPY_REDIRECT_URL")

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=spotipy_client_id,
    client_secret=spotipy_client_secret,
    redirect_uri=spotipy_redirect_url,
    cache_path="token.txt",
    scope=scope
))
# print(user_id)

response = requests.get(f"{URL}{date}/")
top100 = response.text

soup = BeautifulSoup(top100,"html.parser")

song_tags = soup.find_all(class_="chart-entry__title")

songs = [song.getText() for song in song_tags]


track_uris = []
for song in songs:
    try:
        track_uris.append(sp.search(q=f"track:{song} year:{year}")['tracks']['items'][0]['uri'])
    except Exception as e:
        print("Couldn't find the song on Spotify. Skipped")

print(track_uris)



user_id = sp.current_user()["id"]

playlist = sp.user_playlist_create(
    user = user_id,
    name = f"{date} BillBoard 100",
    public = False
)

print(playlist['id'])