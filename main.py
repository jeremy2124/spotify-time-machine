"""Spotify Musical Time Machine

Enter a date, and the script scrapes the Billboard Hot 100 for that day
and creates a private Spotify playlist with those songs.
"""
import os

import requests
import spotipy
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

# --- Scraping Billboard Hot 100 ---
date = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD: ")
header = {"User-Agent": "Mozilla/5.0"}
response = requests.get(f"https://www.billboard.com/charts/hot-100/{date}", headers=header)
soup = BeautifulSoup(response.text, "html.parser")
song_names = [song.getText().strip() for song in soup.select("li ul li h3")]

# --- Spotify authentication (keys from .env) ---
sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id=os.environ["SPOTIPY_CLIENT_ID"],
        client_secret=os.environ["SPOTIPY_CLIENT_SECRET"],
        redirect_uri=os.environ.get("SPOTIPY_REDIRECT_URI", "http://example.com"),
        scope="playlist-modify-private",
        show_dialog=True,
        cache_path=".cache",
    )
)
user_id = sp.current_user()["id"]

# --- Searching Spotify for songs by title ---
song_uris = []
year = date.split("-")[0]
for song in song_names:
    result = sp.search(q=f"track:{song} year:{year}", type="track")
    try:
        song_uris.append(result["tracks"]["items"][0]["uri"])
    except IndexError:
        print(f"{song} doesn't exist in Spotify. Skipped.")

# --- Creating a private playlist and adding the songs ---
playlist = sp.user_playlist_create(user=user_id, name=f"{date} Billboard 100", public=False)
sp.playlist_add_items(playlist_id=playlist["id"], items=song_uris)
print(f"Playlist created with {len(song_uris)} songs.")
