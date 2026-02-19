#This File is used to generate the refresh token for the Spotify API. 
#It should be run once and then deleted. 
# The refresh token will be printed to console - add it to your .env file as SPOTIPY_REFRESH_TOKEN

import os
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth

# Load environment variables from .env file
load_dotenv()

CLIENT_ID = os.getenv('SPOTIPY_CLIENT_ID')
CLIENT_SECRET = os.getenv('SPOTIPY_CLIENT_SECRET')
REDIRECT_URI = os.getenv('SPOTIPY_REDIRECT_URI', 'http://127.0.0.1:8888/callback')
SCOPE = "playlist-modify-public playlist-modify-private user-top-read"

if not CLIENT_ID or not CLIENT_SECRET:
    raise ValueError("SPOTIPY_CLIENT_ID and SPOTIPY_CLIENT_SECRET must be set in .env file")

sp_oauth = SpotifyOAuth(
    client_id=CLIENT_ID, 
    client_secret=CLIENT_SECRET, 
    redirect_uri=REDIRECT_URI, 
    scope=SCOPE
)

# Trigger browser login and get refresh token
token_info = sp_oauth.get_access_token(as_dict=False)
refresh_token = sp_oauth.get_cached_token()['refresh_token']
print(f"Refresh token: {refresh_token}")
print(f"\nAdd this to your .env file:")
print(f"SPOTIPY_REFRESH_TOKEN={refresh_token}")
