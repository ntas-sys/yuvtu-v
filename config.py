from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
PLAYLIST_FILE = DATA_DIR / "playlist.json"

UPDATE_KEY = "CHANGE_ME"

CACHE_MINUTES = 30
