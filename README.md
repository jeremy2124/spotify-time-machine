# Spotify Musical Time Machine

Enter any date and the script scrapes the **Billboard Hot 100** for that day, searches every song with the **Spotify API** and creates a private playlist with them.

## Features

- Web scraping with BeautifulSoup
- OAuth 2.0 authentication with Spotipy
- Search and playlist creation through the Spotify Web API
- Songs that are not on Spotify are skipped

## Tech stack

Python, BeautifulSoup, Spotipy, Spotify Web API, OAuth 2.0

## Setup

```bash
git clone <repo-url>
cd <repo-folder>
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS / Linux
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and fill in your own values. The `.env` file is ignored by Git, so no keys or passwords end up on GitHub.

Run:

```bash
python main.py
```

## Kurzbeschreibung (Deutsch)

Python-Skript, das die Billboard-Charts eines beliebigen Datums ausliest und daraus automatisch eine Spotify-Playlist erstellt. Schwerpunkte: Web-Scraping und OAuth-2.0-Authentifizierung.

---

Built as part of the Udemy course *100 Days of Code: The Complete Python Pro Bootcamp*.
